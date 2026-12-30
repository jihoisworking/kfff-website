"""
Notion -> KFFF 사이트 콘텐츠 연동

Notion을 "글쓰기 관리자 페이지" 대신 사용하기 위한 최소 클라이언트입니다.
NOTION_TOKEN 환경변수(Notion Integration의 Internal Integration Secret)가 설정되어 있으면
실제 Notion API를 호출하고, 없으면 sample_data.py 의 더미 데이터로 자동 대체되어
언제든 `python3 build.py` 로 사이트를 미리 볼 수 있습니다.

필요한 Notion 데이터베이스 ID는 config.json 에 설정합니다 (README 참고).
"""

import os
import json
import time
import urllib.request
import urllib.error

NOTION_VERSION = "2026-03-11"
NOTION_TOKEN = os.environ.get("NOTION_TOKEN", "").strip()
API_BASE = "https://api.notion.com/v1"


def is_configured():
    return bool(NOTION_TOKEN)


def _request(method, path, payload=None, _retries=4):
    url = f"{API_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {NOTION_TOKEN}")
    req.add_header("Notion-Version", NOTION_VERSION)
    req.add_header("Content-Type", "application/json")
    for attempt in range(_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            # 429(rate limit)/5xx는 병렬 호출 시 흔히 발생 — 재시도로 흡수.
            if e.code == 429 or e.code >= 500:
                if attempt < _retries:
                    wait = float(e.headers.get("Retry-After", 0)) if e.headers else 0
                    time.sleep(max(wait, 0.5 * (attempt + 1)))
                    continue
            body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Notion API 오류 {e.code}: {body}") from e


def query_database(data_source_id, filter_=None, sorts=None):
    """데이터 소스(2025-09-03+ API의 데이터베이스 단위)의 모든 행(페이지)을
    페이지네이션 처리하여 반환. (구 버전 API의 '데이터베이스 쿼리'에 해당)"""
    results = []
    payload = {}
    if filter_:
        payload["filter"] = filter_
    if sorts:
        payload["sorts"] = sorts
    cursor = None
    while True:
        if cursor:
            payload["start_cursor"] = cursor
        data = _request("POST", f"/data_sources/{data_source_id}/query", payload)
        results.extend(data.get("results", []))
        if data.get("has_more"):
            cursor = data.get("next_cursor")
            time.sleep(0.2)
        else:
            break
    return results


def get_page_blocks(block_id):
    """페이지(또는 블록)의 하위 블록 전체를 재귀적으로 가져오지 않고 1depth만 반환.
    (중첩 리스트/토글 등 깊은 중첩은 필요 시 확장)"""
    results = []
    cursor = None
    while True:
        path = f"/blocks/{block_id}/children?page_size=100"
        if cursor:
            path += f"&start_cursor={cursor}"
        data = _request("GET", path)
        results.extend(data.get("results", []))
        if data.get("has_more"):
            cursor = data.get("next_cursor")
            time.sleep(0.2)
        else:
            break
    return results


# ---- 속성(property) 값 추출 헬퍼 ----

def prop_title(prop):
    if not prop or prop.get("type") != "title":
        return ""
    return "".join(t.get("plain_text", "") for t in prop.get("title", []))


def prop_rich_text(prop):
    if not prop or prop.get("type") != "rich_text":
        return ""
    return "".join(t.get("plain_text", "") for t in prop.get("rich_text", []))


def prop_select(prop):
    if not prop or prop.get("type") != "select" or not prop.get("select"):
        return ""
    return prop["select"].get("name", "")


def prop_multi_select(prop):
    if not prop or prop.get("type") != "multi_select":
        return []
    return [o.get("name", "") for o in prop.get("multi_select", [])]


def prop_checkbox(prop):
    if not prop or prop.get("type") != "checkbox":
        return False
    return bool(prop.get("checkbox"))


def prop_date(prop):
    if not prop or prop.get("type") != "date" or not prop.get("date"):
        return ""
    return prop["date"].get("start", "")


def _fmt_ymd(value):
    # "2024-10-06" / "2024-10-06T10:00:00.000+09:00" -> "2024.10.06"
    if not value:
        return ""
    date_part = value.split("T")[0]
    return date_part.replace("-", ".")


def prop_date_range(prop):
    """날짜(date) 속성을 표시용 문자열로 변환. 예: '2024.10.06' 또는 '2026.10.31 - 2026.11.01'."""
    if not prop or prop.get("type") != "date" or not prop.get("date"):
        return ""
    d = prop["date"]
    start = _fmt_ymd(d.get("start", ""))
    end = _fmt_ymd(d.get("end") or "")
    if not start:
        return ""
    if end and end != start:
        return f"{start} - {end}"
    return start


def prop_files(prop):
    if not prop or prop.get("type") != "files":
        return []
    urls = []
    for f in prop.get("files", []):
        if f.get("type") == "file":
            urls.append(f["file"]["url"])
        elif f.get("type") == "external":
            urls.append(f["external"]["url"])
    return urls


def download_file(url, dest_path, timeout=20):
    """원격 파일을 dest_path에 저장. 노션의 '파일' 속성 URL은 서명된 임시 링크라
    약 1시간 후 만료되므로, 빌드 시점에 즉시 다운로드해 정적 파일로 영구 보관하기 위함.
    성공하면 True, 실패하면 False."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        with open(dest_path, "wb") as f:
            f.write(data)
        return True
    except Exception as e:  # noqa: BLE001 - 빌드가 이미지 하나 때문에 실패하면 안 됨
        print(f"  (경고) 이미지 다운로드 실패, 원본 링크로 대체: {url[:90]}... ({e})")
        return False


def prop_number(prop):
    if not prop or prop.get("type") != "number":
        return None
    return prop.get("number")


def slugify(text, fallback_id=""):
    import re
    s = text.strip().lower()
    s = re.sub(r"[^\w가-힣\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = s.strip("-")
    return s or fallback_id[:8]


# ---- Notion 블록 -> HTML 변환 ----

def _rich_text_to_html(rich_text_list):
    out = []
    for t in rich_text_list:
        text = t.get("plain_text", "")
        text = (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        ann = t.get("annotations", {})
        if ann.get("code"):
            text = f"<code>{text}</code>"
        if ann.get("bold"):
            text = f"<strong>{text}</strong>"
        if ann.get("italic"):
            text = f"<em>{text}</em>"
        if ann.get("strikethrough"):
            text = f"<s>{text}</s>"
        href = t.get("href")
        if href:
            text = f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'
        out.append(text)
    return "".join(out)


def blocks_to_html(blocks):
    """Notion 블록 리스트를 간단한 HTML 문자열로 변환 (1depth 기준)."""
    html = []
    list_stack = None  # 'ul' or 'ol'

    def close_list():
        nonlocal list_stack
        if list_stack:
            html.append(f"</{list_stack}>")
            list_stack = None

    for b in blocks:
        btype = b.get("type")
        if btype == "paragraph":
            close_list()
            text = _rich_text_to_html(b["paragraph"].get("rich_text", []))
            html.append(f"<p>{text}</p>" if text else "<p>&nbsp;</p>")
        elif btype in ("heading_1", "heading_2", "heading_3"):
            close_list()
            tag = {"heading_1": "h2", "heading_2": "h3", "heading_3": "h3"}[btype]
            text = _rich_text_to_html(b[btype].get("rich_text", []))
            html.append(f"<{tag}>{text}</{tag}>")
        elif btype == "bulleted_list_item":
            if list_stack != "ul":
                close_list()
                html.append("<ul>")
                list_stack = "ul"
            text = _rich_text_to_html(b["bulleted_list_item"].get("rich_text", []))
            html.append(f"<li>{text}</li>")
        elif btype == "numbered_list_item":
            if list_stack != "ol":
                close_list()
                html.append("<ol>")
                list_stack = "ol"
            text = _rich_text_to_html(b["numbered_list_item"].get("rich_text", []))
            html.append(f"<li>{text}</li>")
        elif btype == "to_do":
            close_list()
            checked = b["to_do"].get("checked")
            text = _rich_text_to_html(b["to_do"].get("rich_text", []))
            mark = "☑" if checked else "☐"
            html.append(f"<p>{mark} {text}</p>")
        elif btype == "quote":
            close_list()
            text = _rich_text_to_html(b["quote"].get("rich_text", []))
            html.append(f"<blockquote>{text}</blockquote>")
        elif btype == "divider":
            close_list()
            html.append("<hr>")
        elif btype == "image":
            close_list()
            img = b["image"]
            url = img.get("file", {}).get("url") or img.get("external", {}).get("url", "")
            caption = _rich_text_to_html(img.get("caption", []))
            html.append(f'<img src="{url}" alt="{caption}" loading="lazy">')
        elif btype == "callout":
            close_list()
            text = _rich_text_to_html(b["callout"].get("rich_text", []))
            html.append(f'<blockquote>{text}</blockquote>')
        else:
            # 지원하지 않는 블록 타입은 건너뜀 (예: table, embed 등은 추후 확장)
            continue

    close_list()
    return "\n".join(html)
