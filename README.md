# 대한플래그풋볼연맹 (KFFF) 웹사이트

Notion에 글을 쓰면 자동으로 반영되는 정적 웹사이트입니다. 서버를 따로 운영할 필요가 없고,
무료 호스팅(GitHub Pages)에 올라갑니다.

## 구조

```
site/
  templates/      화면 레이아웃 (Jinja2)
  static/         CSS, 로고/사진 등 고정 이미지
  scripts/
    notion_client.py    Notion API 호출 + 블록→HTML 변환
    content_source.py   Notion 또는 샘플 데이터 선택해서 템플릿에 넘겨줌
    sample_data.py       Notion 미연동 시 쓰이는 예시 콘텐츠
  config.json      Notion 데이터베이스 ID 목록
  build.py         전체 사이트를 dist/ 에 생성하는 빌드 스크립트
  dist/            빌드 결과물 (배포 대상, git에는 올리지 않음)
  .github/workflows/deploy.yml   자동 빌드 + 배포 (GitHub Actions)
```

## 콘텐츠 관리 (글쓰기)

Notion 워크스페이스에 **"KFFF 웹사이트 콘텐츠"** 페이지가 있고, 그 아래 7개의 데이터베이스가 있습니다.

| 데이터베이스 | 용도 |
|---|---|
| 공지사항 | 홈 공지 + `/notices/` |
| 뉴스 | `/news/` |
| 갤러리 | `/gallery/` (사진 첨부) |
| 대회 | `/competitions/` |
| 팀 | `/teams/` |
| 조직도 | `/intro/org-chart/` |
| 페이지 | 인사말·정관·경기규정·증명서발급 등 고정 페이지 |

각 항목마다 **"공개"** 체크박스가 있습니다. **체크해야만 사이트에 노출**되므로,
초안을 쓰다가 준비되면 체크하는 방식으로 쓰시면 됩니다.

글(페이지)의 본문은 Notion 페이지 안에 자유롭게 작성하면 됩니다 (제목, 목록, 이미지, 인용 등
기본적인 서식 지원). 글을 쓰고 저장하면 **최대 20분 안에** 자동으로 사이트에 반영됩니다
(아래 "자동 배포" 참고). 지금 당장 반영하고 싶으면 GitHub 저장소의 Actions 탭에서
"Build and deploy KFFF site" 워크플로를 수동 실행(Run workflow)하면 즉시 반영됩니다.

## 처음 설정하기

### 1. Notion 개인 액세스 토큰(PAT) 만들기

지금 Claude가 연결한 것은 대화용 연동이라, 사이트가 24시간 자동으로 Notion을 읽어오려면
별도의 토큰이 하나 더 필요합니다. (2026년 기준 Notion 개발자 설정 화면 UI)

1. https://www.notion.so/developers/tokens 접속 (로그인: flagfootballkor@gmail.com)
   — Notion 안에서는 설정(⚙) → `개발자` → `개인 액세스 토�큰`
2. **"New token"** 클릭
3. 이름: `KFFF 웹사이트` 입력
4. 기능(capabilities)에서 **"Notion API"** 만 체크 (Workers는 불필요)
5. 워크스페이스 선택 창이 뜨면 "대한플래그풋볼연맹님의 워크스페이스" 선택
6. 만료 기간은 원하는 대로 (예: 1년 — 만료되면 그때 다시 만들어서 교체하면 됩니다)
7. **"Create token"** → 토큰 값 복사 (다시 볼 수 없으니 꼭 저장해두세요)

PAT는 토큰을 만든 사람 본인의 권한을 그대로 사용하기 때문에, 예전 방식과 달리
**페이지에 별도로 "연결 추가"를 할 필요가 없습니다.** 본인이 Notion에서 볼 수 있는
내용이면 이 토큰으로도 그대로 읽어올 수 있습니다.

### 2. GitHub 저장소 만들기

1. https://github.com 에서 새 저장소 생성 (예: `kfff-website`), Private 또는 Public 선택
2. 이 `site/` 폴더 전체 내용을 저장소에 업로드 (GitHub 웹 UI의 "Add file → Upload files"로도 가능)
3. 저장소 `Settings → Secrets and variables → Actions → New repository secret`
   - Name: `NOTION_TOKEN`
   - Value: 위에서 복사한 `ntn_...` 키
4. 저장소 `Settings → Pages → Build and deployment → Source` 를 **GitHub Actions** 로 설정
5. `Actions` 탭에서 `deploy.yml` 워크플로가 자동 실행되는지 확인 (처음엔 수동으로 Run workflow)

빌드가 성공하면 `https://<깃허브계정>.github.io/kfff-website/` 주소로 사이트가 뜹니다.

### 3. kfff.org 도메인 연결

도메인 관리 권한(가비아/후이즈 등 등록기관 로그인)이 있는 분이 DNS에 아래를 추가합니다.

- `A` 레코드 4개 (루트 도메인 `kfff.org`):
  - 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153
- (www 도 쓰려면) `CNAME` 레코드: `www` → `<깃허브계정>.github.io`

그 다음 GitHub 저장소 `Settings → Pages → Custom domain` 에 `kfff.org` 입력 후 저장하면
HTTPS 인증서가 자동 발급됩니다. (`.github/workflows/deploy.yml` 이 빌드마다 `CNAME` 파일을
자동으로 넣어주므로 매번 다시 설정할 필요는 없습니다.)

**중요**: 커스텀 도메인 연결이 끝나면 `config.json` 의 `"base_url"` 값을
`"/kfff-website"` 에서 **`""`(빈 문자열)로 바꾸고 다시 커밋**해야 합니다.
(지금은 `https://jihoisworking.github.io/kfff-website/` 처럼 하위 경로로 서비스되기 때문에
`/kfff-website` 를 붙여둔 상태이고, `kfff.org` 로 연결되면 루트 경로로 바뀌기 때문입니다.)

## 로컬에서 미리보기 (선택)

Notion 토큰 없이도 샘플 데이터로 바로 빌드해볼 수 있습니다.

```bash
pip install -r requirements.txt
python3 build.py
cd dist && python3 -m http.server 8000
# http://localhost:8000 접속
```

실제 Notion 데이터로 빌드하려면:

```bash
export NOTION_TOKEN=ntn_xxx...
python3 build.py
```

## 자동 배포

`.github/workflows/deploy.yml` 이 다음 경우에 자동으로 다시 빌드 + 배포합니다.

- 20분마다 (Notion에 새로 쓴 글 반영)
- 코드를 GitHub에 새로 올렸을 때(push)
- Actions 탭에서 수동 실행했을 때

## 참고: 아직 빠진 것

- 조직도 / 갤러리 데이터베이스는 실제 데이터를 넣지 않았습니다 (실명·실제 사진을 임의로
  채워 넣을 수 없어 비워두었습니다). Notion에서 직접 채워주세요.
- 팀/대회 데이터는 예시로 몇 개만 넣어두었습니다. 실제 현황으로 교체해 주세요.
