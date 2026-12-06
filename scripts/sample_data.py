"""
Notion 미연동 상태에서 사이트를 바로 빌드/미리보기 할 수 있도록 하는 샘플 콘텐츠.
실제 운영 시에는 content_source.py 가 Notion 데이터로 자동 대체합니다.
"""

FOUNDED_YEAR = 1999

STATS = {"annual_events": 4, "total_events": "26+"}

NOTICES = [
    {
        "slug": "2026-season-league-recruit",
        "tag": "모집",
        "pinned": True,
        "title": "2026 시즌 정규 리그 참가팀 모집 안내",
        "date": "2026-01-15",
        "author": "대회운영팀",
        "body_html": "<p>2026년 정규 시즌 리그에 참가할 팀을 모집합니다. 참가를 희망하는 팀은 기한 내 신청서를 제출해 주시기 바랍니다.</p><h2>모집 개요</h2><ul><li>모집 기간: 2025.12.01 ~ 2026.01.15</li><li>참가 자격: 연맹 등록 선수 12명 이상 보유 팀</li><li>신청 방법: 사무국 이메일(info@kfff.org) 접수</li></ul>",
    },
    {
        "slug": "national-team-tryout-2026",
        "tag": "선발",
        "pinned": False,
        "title": "국가대표 선수단 공개 선발 트라이아웃",
        "date": "2026-02-01",
        "author": "대표팀운영팀",
        "body_html": "<p>2026년 국제대회 출전을 대비한 국가대표 선수단 공개 트라이아웃을 실시합니다.</p><h2>일정</h2><p>2026년 2월 중 진행 예정이며, 세부 일정은 추후 공지됩니다.</p>",
    },
    {
        "slug": "rule-amendment-2026",
        "tag": "공지",
        "pinned": False,
        "title": "경기 규정 개정안 안내 (2026년 적용)",
        "date": "2025-12-01",
        "author": "심판위원회",
        "body_html": "<p>2026년 시즌부터 적용되는 경기 규정 개정 사항을 안내드립니다. 자세한 내용은 자료실의 경기 규정 페이지에서 확인하실 수 있습니다.</p>",
    },
    {
        "slug": "coach-certificate-application",
        "tag": "공지",
        "pinned": False,
        "title": "지도자 자격증 발급 신청 접수 시작",
        "date": "2025-11-20",
        "author": "사무국",
        "body_html": "<p>지도자 자격증 발급 신청 접수를 시작합니다. 신청 방법 및 구비서류는 자료실의 증명서 발급 페이지를 참고해 주세요.</p>",
    },
]

NEWS = [
    {
        "slug": "camp-beezy-vol6",
        "badge": "CAMP BEEZY",
        "title": "CAMP BEEZY VOL.6, 역대 최다 인원 참가로 마무리",
        "summary": "유소년 클리닉과 친선 경기가 함께 진행된 이번 캠프는 참가자들의 큰 호응 속에 막을 내렸습니다.",
        "date": "2025-11-28",
        "image": "",
        "body_html": "<p>유소년 클리닉과 친선 경기가 함께 진행된 이번 캠프는 역대 최다 인원이 참가한 가운데 성황리에 마무리되었습니다.</p>",
    },
    {
        "slug": "2025-championship",
        "badge": "리그",
        "title": "2025 왕중왕전, 접전 끝에 우승팀 확정",
        "summary": "시즌 마지막 경기까지 긴장을 놓을 수 없었던 왕중왕전 결승전 소식을 전해드립니다.",
        "date": "2025-11-10",
        "image": "",
        "body_html": "<p>시즌 마지막 경기까지 긴장을 놓을 수 없었던 왕중왕전 결승전이 펼쳐졌습니다.</p>",
    },
    {
        "slug": "national-team-asia-friendly",
        "badge": "국가대표",
        "title": "국가대표팀, 아시아 친선대회 참가 결정",
        "summary": "대표팀 운영위원회는 내년 상반기 아시아 지역 친선대회 참가를 확정했습니다.",
        "date": "2025-10-22",
        "image": "",
        "body_html": "<p>대표팀 운영위원회는 내년 상반기 아시아 지역 친선대회 참가를 확정했습니다.</p>",
    },
]

GALLERY = [
    {"caption": "낫소 플래그풋볼 챌린지", "image": ""},
    {"caption": "시상식", "image": ""},
    {"caption": "팀 단체사진", "image": ""},
    {"caption": "유소년 클리닉", "image": ""},
]

COMPETITIONS = [
    {
        "title": "2026 정규 시즌 리그",
        "status": "모집중",
        "period": "2026.03 - 2026.10",
        "location": "서울 일원",
        "summary": "연중 운영되는 정규 리그로, 등록팀을 대상으로 진행됩니다.",
        "image": "",
    },
    {
        "title": "왕중왕전",
        "status": "진행예정",
        "period": "2026.11",
        "location": "서울 일원",
        "summary": "시즌 정규 리그 결과를 바탕으로 한 연말 결선 토너먼트입니다.",
        "image": "",
    },
    {
        "title": "낫소 플래그풋볼 챌린지",
        "status": "종료",
        "period": "2025.09",
        "location": "서울 일원",
        "summary": "대학 및 클럽 팀이 참가한 친선 챌린지 대회입니다.",
        "image": "",
    },
]

TEAMS = [
    {"name": "BEOM LIONS", "region": "서울"},
    {"name": "ZODIAC", "region": "서울"},
    {"name": "YONSEI EAGLES", "region": "서울"},
    {"name": "XIDIAC", "region": "서울"},
]

ORG_CHART = [
    {
        "title": "임원진",
        "members": [
            {"role": "회장", "name": "OOO"},
            {"role": "부회장", "name": "OOO"},
            {"role": "사무총장", "name": "OOO"},
        ],
    },
    {
        "title": "위원회",
        "members": [
            {"role": "경기위원회", "name": "OOO 위원장"},
            {"role": "심판위원회", "name": "OOO 위원장"},
            {"role": "대표팀운영위원회", "name": "OOO 위원장"},
        ],
    },
]

HISTORY = [
    {
        "year": "2018",
        "entries": [
            {"month": "05", "content": "연맹 연혁 샘플 데이터입니다. 실제 데이터는 Notion 연동 시 표시됩니다."},
        ],
    },
    {
        "year": "2000",
        "entries": [
            {"month": "01", "content": "제1회 전국 종별 플래그풋볼 선수권대회 개최"},
        ],
    },
    {
        "year": "1999",
        "entries": [
            {"month": "09", "content": "미 NFL(프로미식축구협회)에서 Flag Football 보급을 위한 코치클리닉"},
        ],
    },
]

PAGES = {
    "greeting": {
        "title": "인사말",
        "crumb_label": "소개",
        "body_html": "<p>안녕하십니까, 대한플래그풋볼연맹 홈페이지를 찾아주신 여러분께 감사드립니다.</p><p>대한플래그풋볼연맹은 1999년 창립 이래 플래그풋볼의 저변 확대와 국가대표 선수단 육성을 위해 힘써왔습니다. 앞으로도 공정한 대회 운영과 선수 복지 향상을 위해 최선을 다하겠습니다.</p><p>감사합니다.</p>",
    },
    "bylaws": {
        "title": "정관",
        "crumb_label": "소개",
        "body_html": "<p>사단법인 대한플래그풋볼연맹 정관 전문은 추후 게시 예정입니다.</p>",
    },
    "rules": {
        "title": "경기 규정",
        "crumb_label": "자료실",
        "body_html": "<p>대한플래그풋볼연맹 공식 경기 규정은 추후 게시 예정입니다.</p>",
    },
    "certificate": {
        "title": "증명서 발급",
        "crumb_label": "자료실",
        "body_html": "<p>선수 등록증, 지도자 자격증 등 증명서 발급 절차를 안내합니다. 신청은 사무국(info@kfff.org)으로 문의해 주세요.</p>",
    },
}
