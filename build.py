#!/usr/bin/env python3
"""
대한플래그풋볼연맹 정적 사이트 빌더.

사용법:
    python3 build.py

실행하면 dist/ 폴더에 배포 가능한 정적 HTML 사이트가 생성됩니다.
Netlify, Cloudflare Pages, Vercel(정적 모드), GitHub Pages 어디든 dist/ 폴더만
그대로 올리면 동작합니다.
"""

import os
import shutil
import sys
import datetime
import hashlib
import math
from concurrent.futures import ThreadPoolExecutor

HERE_EARLY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_EARLY, "scripts"))
import content_source as cs  # noqa: E402

from jinja2 import Environment, FileSystemLoader, select_autoescape

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(HERE, "templates")
STATIC_DIR = os.path.join(HERE, "static")
DIST_DIR = os.path.join(HERE, "dist")

PAGE_SIZE = cs.CONFIG.get("page_size", 10)
BASE_URL = cs.CONFIG.get("base_url", "").rstrip("/")

env = Environment(
    loader=FileSystemLoader(TEMPLATES_DIR),
    autoescape=select_autoescape(["html"]),
)

# CSS가 바뀌면 주소도 바뀌게 해서, 방문자가 캐시된 이전 디자인을 보지 않도록 한다.
with open(os.path.join(STATIC_DIR, "css", "site.css"), "rb") as _f:
    CSS_VERSION = hashlib.sha1(_f.read()).hexdigest()[:8]

COMMON_CTX = {
    "css_version": CSS_VERSION,
    "base_url": BASE_URL,
    "year": datetime.date.today().year,
    "section": None,
}


def write_html(rel_path, html):
    """rel_path 예: 'notices/index.html' 혹은 'notices/some-slug/index.html'"""
    out_path = os.path.join(DIST_DIR, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)


def render(template_name, out_rel_path, **ctx):
    full_ctx = {**COMMON_CTX, **ctx}
    html = env.get_template(template_name).render(**full_ctx)
    write_html(out_rel_path, html)
    print(f"  -> {out_rel_path}")


def build_paginated_list(items, list_path, page_title, section):
    total = len(items)
    pages = max(1, math.ceil(total / PAGE_SIZE))
    for p in range(1, pages + 1):
        chunk = items[(p - 1) * PAGE_SIZE: p * PAGE_SIZE]
        pagination = None
        if pages > 1:
            pagination = {
                "pages": [{"num": i, "current": i == p, "url": f"{BASE_URL}/{list_path}/" if i == 1 else f"{BASE_URL}/{list_path}/page/{i}/"} for i in range(1, pages + 1)],
                "prev": (f"{BASE_URL}/{list_path}/" if p - 1 == 1 else f"{BASE_URL}/{list_path}/page/{p-1}/") if p > 1 else None,
                "next": f"{BASE_URL}/{list_path}/page/{p+1}/" if p < pages else None,
            }
        out_rel = f"{list_path}/index.html" if p == 1 else f"{list_path}/page/{p}/index.html"
        render("list.html", out_rel, items=chunk, list_path=list_path, page_title=page_title,
               pagination=pagination, section=section)


def main():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    print("정적 자원 복사 중...")
    shutil.copytree(STATIC_DIR, os.path.join(DIST_DIR, "static"))

    print(f"Notion 연동 상태: {'사용' if cs.nc.is_configured() else '미사용 (샘플 데이터로 빌드)'}")

    # 홈
    print("홈페이지 빌드 중...")
    notices = cs.get_notices()
    news = cs.get_news()
    gallery = cs.get_gallery()
    render("index.html", "index.html",
           founded_year=cs.get_founded_year(), stats=cs.get_stats(),
           notices=notices, news=news, gallery=gallery, section="home")

    # 공지사항
    # 본문(블록) 조회는 글 개수만큼 Notion API 호출이 필요해 빌드 시간의 대부분을
    # 차지하므로, 이미 가진 목록(notices/news)에 병렬로 본문만 채워 넣는다.
    print("공지사항 빌드 중...")
    build_paginated_list(notices, "notices", "공지사항", "notices")
    with ThreadPoolExecutor(max_workers=6) as pool:
        notice_details = list(pool.map(lambda n: cs.fill_detail_body(n, cs.sample.NOTICES), notices))
    for n, detail in zip(notices, notice_details):
        if detail:
            render("detail.html", f"notices/{n['slug']}/index.html",
                   item=detail, list_path="notices", list_label="공지사항", section="notices")

    # 뉴스
    print("뉴스 빌드 중...")
    build_paginated_list(news, "news", "뉴스", "media")
    with ThreadPoolExecutor(max_workers=6) as pool:
        news_details = list(pool.map(lambda n: cs.fill_detail_body(n, cs.sample.NEWS), news))
    for n, detail in zip(news, news_details):
        if detail:
            render("detail.html", f"news/{n['slug']}/index.html",
                   item=detail, list_path="news", list_label="뉴스", section="media")

    # 갤러리
    print("갤러리 빌드 중...")
    render("gallery.html", "gallery/index.html", items=gallery, section="media")

    # 대회 / 팀
    print("대회·팀 빌드 중...")
    comp_items = cs.get_competitions()
    render(
        "competitions.html", "competitions/index.html",
        all_items=comp_items,
        kfff_items=[c for c in comp_items if "KFFF 주최" in c.get("category", [])],
        intl_items=[c for c in comp_items if "국제·해외" in c.get("category", [])],
        section="competitions",
    )
    render("teams.html", "teams/index.html", items=cs.get_teams(), section="competitions")

    # 소개
    print("소개 페이지 빌드 중...")
    render("org_chart.html", "intro/org-chart/index.html", org_groups=cs.get_org_chart(), section="intro")
    render("history.html", "intro/history/index.html", history_groups=cs.get_history(), section="intro")
    for slug, out in [("greeting", "intro/greeting/index.html"), ("sport-intro", "intro/sport-intro/index.html"), ("bylaws", "intro/bylaws/index.html")]:
        page = cs.get_page(slug)
        if page:
            render("simple_page.html", out, page_title=page["title"],
                   crumb_label=page.get("crumb_label", "소개"),
                   body_html=page["body_html"].replace("{base_url}", BASE_URL), section="intro")

    # 자료실
    print("자료실 빌드 중...")
    for slug, out in [("rules", "resources/rules/index.html"), ("certificate", "resources/certificate/index.html")]:
        page = cs.get_page(slug)
        if page:
            render("simple_page.html", out, page_title=page["title"],
                   crumb_label=page.get("crumb_label", "자료실"),
                   body_html=page["body_html"].replace("{base_url}", BASE_URL), section="resources")

    print(f"\n빌드 완료 -> {DIST_DIR}")
    print("로컬 미리보기: cd dist && python3 -m http.server 8000")


if __name__ == "__main__":
    main()
