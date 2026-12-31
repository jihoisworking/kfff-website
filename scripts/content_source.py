"""
템플릿에 넘길 콘텐츠를 모으는 레이어.
config.json 에 지정된 Notion 데이터베이스가 있고 NOTION_TOKEN 이 설정되어 있으면
실제 Notion 데이터를 사용하고, 그렇지 않으면 섹션별로 sample_data.py 값으로 대체합니다.
(즉, 일부만 Notion으로 전환해도 나머지는 샘플로 정상 빌드됩니다.)
"""

import hashlib
import json
import os
from urllib.parse import urlparse

import notion_client as nc
import sample_data as sample

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(HERE)
IMAGE_CACHE_DIR = os.path.join(SITE_ROOT, "dist", "static", "img", "notion-cache")


def load_config():
    cfg_path = os.path.join(SITE_ROOT, "config.json")
    if os.path.exists(cfg_path):
        with open(cfg_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


CONFIG = load_config()


def _db_id(key):
    val = CONFIG.get(key, "")
    return val.strip() if val else ""


def _use_notion(key):
    return nc.is_configured() and bool(_db_id(key))


def _cache_remote_image(url):
    """노션 '파일' 속성의 서명된 임시 URL(약 1시간 후 만료)을 빌드 시점에 다운로드해
    dist/ 안의 영구 정적 파일로 바꿔치기한다. 그대로 두면 사이트가 재빌드된 지
    1시간만 지나도 사진이 깨져 보이는 문제가 생긴다. 다운로드에 실패하면(네트워크
    차단 등) 완전히 깨지는 것보다는 낫도록 원본 URL을 그대로 반환한다."""
    if not url:
        return url
    parsed = urlparse(url)
    ext = os.path.splitext(parsed.path)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"):
        ext = ".jpg"
    # 서명/만료 파라미터가 담긴 쿼리스트링은 제외하고 경로만으로 안정적인 캐시 키 생성.
    digest = hashlib.sha1(parsed.path.encode("utf-8")).hexdigest()[:20]
    filename = f"{digest}{ext}"
    dest_path = os.path.join(IMAGE_CACHE_DIR, filename)
    if nc.download_file(url, dest_path):
        base = CONFIG.get("base_url", "").rstrip("/")
        return f"{base}/static/img/notion-cache/{filename}"
    return url


def get_founded_year():
    return sample.FOUNDED_YEAR


def get_stats():
    return sample.STATS


def get_notices():
    if not _use_notion("notices_db"):
        return sample.NOTICES
    rows = nc.query_database(_db_id("notices_db"))
    out = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        title = nc.prop_title(props.get("제목"))
        out.append({
            "slug": nc.slugify(title, r["id"]),
            "tag": nc.prop_select(props.get("분류")) or "공지",
            "pinned": nc.prop_checkbox(props.get("고정")),
            "title": title,
            "date": nc.prop_date(props.get("날짜")),
            "author": nc.prop_rich_text(props.get("작성자")),
            "_page_id": r["id"],
        })
    out.sort(key=lambda x: x["date"], reverse=True)
    out.sort(key=lambda x: x["pinned"], reverse=True)
    return out


def fill_detail_body(item, sample_list):
    """목록 조회에서 이미 얻은 항목(item)에 본문(body_html)만 채워 넣는다.
    get_notice_detail/get_news_detail 처럼 슬러그로 전체 목록을 다시 조회하면
    공지/뉴스 개수만큼 Notion 데이터베이스를 반복 재조회하게 되어(빌드가
    매우 느려짐) 이미 가진 item을 그대로 재사용한다. 네트워크 호출(블록
    조회)만 하므로 스레드풀 등 병렬 호출에 사용하기 적합하다."""
    if not item:
        return item
    if "_page_id" in item:
        blocks = nc.get_page_blocks(item["_page_id"])
        item["body_html"] = nc.blocks_to_html(blocks)
    else:
        full = next((n for n in sample_list if n["slug"] == item["slug"]), None)
        if full:
            item["body_html"] = full["body_html"]
    return item


def get_notice_detail(slug):
    items = get_notices()
    match = next((i for i in items if i["slug"] == slug), None)
    return fill_detail_body(match, sample.NOTICES)


def get_news():
    if not _use_notion("news_db"):
        return sample.NEWS
    rows = nc.query_database(_db_id("news_db"))
    out = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        title = nc.prop_title(props.get("제목"))
        images = nc.prop_files(props.get("대표이미지"))
        out.append({
            "slug": nc.slugify(title, r["id"]),
            "badge": nc.prop_select(props.get("분류")) or "뉴스",
            "title": title,
            "summary": nc.prop_rich_text(props.get("요약")),
            "date": nc.prop_date(props.get("날짜")),
            "image": _cache_remote_image(images[0]) if images else "",
            "_page_id": r["id"],
        })
    out.sort(key=lambda x: x["date"], reverse=True)
    return out


def get_news_detail(slug):
    items = get_news()
    match = next((i for i in items if i["slug"] == slug), None)
    return fill_detail_body(match, sample.NEWS)


def get_gallery():
    if not _use_notion("gallery_db"):
        return sample.GALLERY
    rows = nc.query_database(
        _db_id("gallery_db"),
        sorts=[{"property": "날짜", "direction": "descending"}],
    )
    out = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        caption = nc.prop_title(props.get("제목"))
        images = nc.prop_files(props.get("사진"))
        if not images:
            # 사진 속성(파일 업로드) 대신 페이지 본문에 ![](url) 형태로
            # 외부 이미지를 넣은 경우, 본문 블록에서 이미지 URL을 추출한다.
            blocks = nc.get_page_blocks(r["id"])
            images = [
                (b["image"].get("file", {}).get("url")
                 or b["image"].get("external", {}).get("url", ""))
                for b in blocks if b.get("type") == "image"
            ]
            images = [u for u in images if u]
        for url in images or [""]:
            out.append({"caption": caption, "image": _cache_remote_image(url)})
    return out


def get_competitions():
    if not _use_notion("competitions_db"):
        # 샘플 데이터도 동일하게 "기간" 기준으로 정렬해 실제 동작과 맞춘다.
        return sorted(sample.COMPETITIONS, key=lambda x: x.get("period") or "", reverse=True)
    # "기간"은 노션 날짜(date) 속성 — 시작일 기준 최신순 정렬.
    rows = nc.query_database(
        _db_id("competitions_db"),
        sorts=[{"property": "기간", "direction": "descending"}],
    )
    out = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        images = nc.prop_files(props.get("대표이미지"))
        out.append({
            "title": nc.prop_title(props.get("대회명")),
            "status": nc.prop_select(props.get("상태")),
            "period": nc.prop_date_range(props.get("기간")),
            "_period_sort": nc.prop_date(props.get("기간")),
            "location": nc.prop_rich_text(props.get("장소")),
            "summary": nc.prop_rich_text(props.get("설명")),
            "image": _cache_remote_image(images[0]) if images else "",
            # "KFFF 주최" / "국제·해외" 중 하나 이상 포함 가능 (동시 해당 가능) — 값이 없으면 기존 데이터 호환을 위해 KFFF 주최로 간주.
            "category": nc.prop_multi_select(props.get("구분")) or ["KFFF 주최"],
        })
    return _order_competitions(out)


def _order_competitions(items):
    """시작일 최신순. 날짜가 없는 대회는 '종료'가 아니면 맨 위에 '일정 미정'으로, 종료면 맨 뒤로."""
    def undecided(x):
        return not x.get("_period_sort") and x.get("status") != "종료"

    items.sort(key=lambda x: (undecided(x), x.get("_period_sort") or ""), reverse=True)
    for item in items:
        if undecided(item):
            item["period"] = "일정 미정"
    for item in items:
        item.pop("_period_sort", None)
    return items


def get_teams():
    if not _use_notion("teams_db"):
        return sample.TEAMS
    # 팀 데이터 소스에도 날짜 속성이 없어, 작성(생성) 시각 기준 최신순으로 정렬.
    rows = nc.query_database(
        _db_id("teams_db"),
        sorts=[{"timestamp": "created_time", "direction": "descending"}],
    )
    out = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        out.append({
            "name": nc.prop_title(props.get("팀명")),
            "region": nc.prop_rich_text(props.get("지역")),
        })
    return out


def get_org_chart():
    if not _use_notion("org_chart_db"):
        return sample.ORG_CHART
    rows = nc.query_database(_db_id("org_chart_db"))
    groups = {}
    order = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        group = nc.prop_select(props.get("그룹")) or "임원진"
        if group not in groups:
            groups[group] = []
            order.append(group)
        groups[group].append({
            "role": nc.prop_rich_text(props.get("직책")),
            "name": nc.prop_title(props.get("이름")),
        })
    return [{"title": g, "members": groups[g]} for g in order]


def get_history():
    """연혁: 연도별로 그룹핑된 (월, 내용) 목록을 반환."""
    if not _use_notion("history_db"):
        return sample.HISTORY
    rows = nc.query_database(_db_id("history_db"))
    entries = []
    for r in rows:
        props = r["properties"]
        if not nc.prop_checkbox(props.get("공개")):
            continue
        entries.append({
            "year": nc.prop_title(props.get("연도")),
            "month": nc.prop_rich_text(props.get("월")),
            "content": nc.prop_rich_text(props.get("내용")),
        })
    # 연도 내림차순, 같은 연도 내에서는 월 내림차순
    entries.sort(key=lambda x: (x["year"], x["month"]), reverse=True)
    groups = {}
    order = []
    for e in entries:
        y = e["year"]
        if y not in groups:
            groups[y] = []
            order.append(y)
        groups[y].append({"month": e["month"], "content": e["content"]})
    return [{"year": y, "entries": groups[y]} for y in order]


def get_page(slug):
    """소개(인사말/정관), 자료실(경기규정/증명서발급) 등 단순 페이지."""
    if not _use_notion("pages_db"):
        return sample.PAGES.get(slug)
    rows = nc.query_database(_db_id("pages_db"), filter_={
        "property": "slug",
        "rich_text": {"equals": slug},
    })
    if not rows:
        return sample.PAGES.get(slug)
    r = rows[0]
    props = r["properties"]
    blocks = nc.get_page_blocks(r["id"])
    return {
        "title": nc.prop_title(props.get("제목")),
        "crumb_label": nc.prop_select(props.get("분류")) or "",
        "body_html": nc.blocks_to_html(blocks),
    }
