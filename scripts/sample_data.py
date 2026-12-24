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
        "category": ["KFFF 주최"],
    },
    {
        "title": "왕중왕전",
        "status": "진행예정",
        "period": "2026.11",
        "location": "서울 일원",
        "summary": "시즌 정규 리그 결과를 바탕으로 한 연말 결선 토너먼트입니다.",
        "image": "",
        "category": ["KFFF 주최"],
    },
    {
        "title": "낫소 플래그풋볼 챌린지",
        "status": "종료",
        "period": "2025.09",
        "location": "서울 일원",
        "summary": "대학 및 클럽 팀이 참가한 친선 챌린지 대회입니다.",
        "image": "",
        "category": ["KFFF 주최"],
    },
    {
        "title": "IFAF 플래그풋볼 월드 챔피언십",
        "status": "종료",
        "period": "2024.06",
        "location": "핀란드",
        "summary": "국가대표팀이 출전한 국제축구연맹(IFAF) 주관 세계 선수권 대회입니다.",
        "image": "",
        "category": ["국제·해외"],
    },
    {
        "title": "낫소 플래그풋볼 챌린지 (국제 초청전)",
        "status": "진행예정",
        "period": "2026.09",
        "location": "서울 일원",
        "summary": "KFFF가 주최하면서 해외 초청팀도 함께 참가하는 국제 교류전입니다.",
        "image": "",
        "category": ["KFFF 주최", "국제·해외"],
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
    "sport-intro": {
        "title": "종목소개",
        "crumb_label": "소개",
        "body_html": (
            "<p>플래그풋볼(Flag Football)은 몸싸움으로 상대를 쓰러뜨리는 태클 대신, 허리에 찬 벨트의 "
            "깃발(flag)을 떼어내는 것으로 수비를 완성하는 비접촉(non-contact) 풋볼 종목입니다. "
            "미식축구의 전략과 스피드는 그대로 살리면서도 부상 위험은 크게 낮춰, 어린이부터 성인까지 "
            "성별에 상관없이 함께 즐길 수 있는 스포츠로 전 세계적으로 빠르게 성장하고 있습니다.</p>"

            "<h2>기본 규칙</h2>"
            "<table><tr><th>구분</th><th>내용</th></tr>"
            "<tr><td>인원</td><td>5인제 / 7인제 (대회 규정에 따라 상이)</td></tr>"
            "<tr><td>경기 시간</td><td>전·후반 각 20~25분 내외</td></tr>"
            "<tr><td>경기장</td><td>일반 축구장보다 작은 규격의 직사각형 필드</td></tr>"
            "<tr><td>득점</td><td>상대 엔드존 진입 시 터치다운(6점), 추가 득점 플레이 가능</td></tr>"
            "<tr><td>수비</td><td>볼 캐리어의 벨트 깃발을 떼어내면 플레이 종료</td></tr>"
            "</table>"
            "<p>※ 정확한 공식 룰은 <a href=\"{base_url}/resources/rules/\">자료실 &gt; 경기 규정</a>을 참고해 주세요.</p>"

            "<h2>필요 장비</h2>"
            "<table><tr><th>장비</th><th>설명</th></tr>"
            "<tr><td>깃발 벨트(Flag Belt)</td><td>양옆에 깃발이 달린 벨트를 허리에 착용 — 수비가 이 깃발을 떼어내면 플레이 종료</td></tr>"
            "<tr><td>풋볼공</td><td>일반 미식축구공 또는 연령대에 맞는 주니어 사이즈 사용</td></tr>"
            "<tr><td>유니폼</td><td>팀별 저지와 등번호 — 깃발과 겹치지 않도록 벨트가 보이게 착용</td></tr>"
            "<tr><td>신발</td><td>몸싸움이 없어 금속 스터드 없는 고무 스터드화나 운동화로도 참여 가능 (대회별 규정 확인)</td></tr>"
            "<tr><td>마우스가드</td><td>필수는 아니지만 안전을 위해 착용을 권장</td></tr>"
            "</table>"
            "<p>태클 풋볼과 달리 헬멧이나 숄더패드 같은 고가의 보호 장비가 필요 없어, 비교적 적은 비용으로 쉽게 시작할 수 있습니다.</p>"

            "<h2>태클 풋볼과의 차이</h2>"
            "<blockquote>몸으로 부딪히는 태클이 없기 때문에 보호 장비 없이도 안전하게 경기할 수 있고, "
            "인원이 적어 좁은 공간에서도 쉽게 경기를 열 수 있다는 점이 가장 큰 차이입니다.</blockquote>"

            "<h2>왜 플래그풋볼인가</h2>"
            "<ul>"
            "<li>태클이 없어 부상 위험이 낮고, 남녀노소 누구나 함께 즐길 수 있습니다.</li>"
            "<li>적은 인원과 간단한 장비로도 경기를 즐길 수 있어 접근성이 높습니다.</li>"
            "<li>2028 LA 올림픽 정식 종목으로 채택되며 전 세계적으로 관심이 커지고 있습니다.</li>"
            "</ul>"

            "<h2>시작하는 법</h2>"
            "<p>가까운 팀을 찾아 함께 운동하고 싶다면 <a href=\"{base_url}/teams/\">팀 소개 페이지</a>에서 "
            "활동 중인 팀들을 확인해 보세요. 대회 참가를 원한다면 <a href=\"{base_url}/competitions/\">대회 정보</a>에서 "
            "다가오는 일정을 확인하실 수 있습니다.</p>"
        ),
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
