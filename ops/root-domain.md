# 루트 도메인 `banggusukgames.com` 을 이 사이트에 붙이는 절차

## 왜 하는가

두 가지다.

1. **`app-ads.txt`** — AdMob 크롤러는 스토어 등록 개발자 웹사이트의 **도메인
   루트**에서만 읽는다. 서브도메인으로는 안 된다. 광고를 붙일 거면 피할 수 없다.
2. **스토어 심사 칸의 고정 주소** — App Store Connect 와 Play Console 의
   개인정보처리방침 URL 은 환경과 무관한 하나여야 한다.

**서버는 필요 없다.** 전에는 EC2 + Caddy + 인증서를 거쳐야 했는데, 방침을 서버에서
떼어 낸 뒤로는 GitHub Pages 가 루트를 내보내면 된다. 서버가 죽어도 방침과
`app-ads.txt` 는 산다 — 그게 이 구조를 고른 이유다.

## 지금 상태 (2026-12-23 실측)

    banggusukgames.com                     A/AAAA 없음
    www.banggusukgames.com                 없음
    banggusukgames.com                     CAA 없음          ← 인증서 발급 막을 것 없음
    _github-pages-challenge-kingofbuyeo    없음
    dev-api.portal-war.banggusukgames.com  43.200.22.100     ← 건드리지 않는다
    네임서버                                woz/meg.ns.cloudflare.com

    GitHub Pages: build_type=workflow, cname=null, https_enforced=true

깨끗한 상태다. **apex 레코드만 추가하면 되고 기존 레코드는 하나도 건드리지 않는다.**
같은 존에 게임 API 호스트가 살아 있으므로 이 점이 중요하다.

## 순서 — 이 순서를 지켜야 하는 이유가 있다

### 0. 먼저 도메인을 **검증**한다 (GitHub 권장: 저장소에 붙이기 **전에**)

검증하지 않으면 나중에 저장소를 지우거나 Pages 를 끌 때 **다른 GitHub 사용자가 이
도메인으로 자기 사이트를 띄울 수 있다**(도메인 탈취). GitHub 문서의 표현:

> Verifying your domain stops other GitHub users from taking over your custom
> domain and using it to publish their own GitHub Pages site.

- GitHub → 프로필 설정 → **Pages** → **Add a domain** (저장소 설정이 아니다)
- `banggusukgames.com` 입력 → `_github-pages-challenge-kingofbuyeo` TXT 값을 받는다
- Cloudflare DNS 에 그 TXT 추가 → GitHub 에서 **Verify**
- **TXT 는 지우지 않고 그대로 둔다.** 지우면 검증이 풀린다.

### 1. Cloudflare DNS — apex 레코드

Cloudflare 대시보드 → `banggusukgames.com` → **DNS** → **Records** → **Add record**

권장(레코드 하나로 끝난다. Cloudflare 가 apex CNAME 을 자동으로 평탄화한다):

| Type | Name | Target | Proxy |
|---|---|---|---|
| CNAME | `@` | `kingofbuyeo.github.io` | **DNS only (회색 구름)** |

또는 GitHub 문서가 적는 A/AAAA 여덟 줄:

| Type | Name | Value |
|---|---|---|
| A | `@` | 185.199.108.153 |
| A | `@` | 185.199.109.153 |
| A | `@` | 185.199.110.153 |
| A | `@` | 185.199.111.153 |
| AAAA | `@` | 2606:50c0:8000::153 |
| AAAA | `@` | 2606:50c0:8001::153 |
| AAAA | `@` | 2606:50c0:8002::153 |
| AAAA | `@` | 2606:50c0:8003::153 |

> GitHub: "we highly recommend using an `A` record in addition to your `AAAA`
> record, due to slow adoption of IPv6 globally."

**프록시는 끈다(회색 구름).** GitHub 문서는 프록시·CDN 에 대해 **아무 말도 하지
않는다** — 이건 문서화된 지시가 아니라 판단이다. 켜면 Cloudflare 가 TLS 를
종단하므로 GitHub 이 자기 Let's Encrypt 인증서를 발급·검증하는 경로가 흐려지고,
문제가 났을 때 어느 쪽이 원인인지 가릴 수 없게 된다. 먼저 회색으로 **동작하는 것을
확인한 뒤**, 프록시가 필요하면 그때 켠다. 순서가 반대면 무엇이 고쳤는지 모른다.

### 2. GitHub 저장소에 사용자 지정 도메인 설정

**DNS 가 먼저다.** 이걸 먼저 하면 `kingofbuyeo.github.io/banggusuk-legal/` 이
아직 해석되지 않는 도메인으로 리다이렉트되어 **사이트가 통째로 죽는다.**

    gh api -X PUT repos/kingofbuyeo/banggusuk-legal/pages \
      -f cname=banggusukgames.com -F https_enforced=true

> **`CNAME` 파일은 만들지 않는다.** GitHub 문서: "If you are publishing from a
> custom GitHub Actions workflow, no `CNAME` file is created, and any existing
> `CNAME` file is ignored and is not required." 이 저장소는 Actions 배포다.

### 3. 기다린다

- DNS 전파 최대 24시간, 보통 수 분
- HTTPS 는 도메인 설정 후 **최대 1시간**
- 안 되면 저장소 설정에서 도메인을 **뺐다가 다시 넣어** 발급을 재촉한다 (문서 권고)

확인:

    curl -sI https://banggusukgames.com/ | head -1
    curl -s  https://banggusukgames.com/portal-war/ | head -5

### 4. 그때 앱 상수를 바꾼다

`portal_war` 의 `ConsentGate.LegalBaseUrl` 이 아직
`https://kingofbuyeo.github.io/banggusuk-legal/portal-war` 를 본다.
**지금 바꾸지 않는다** — 새 주소가 실제로 200 을 돌려주는 것을 본 뒤에 바꾼다.
그때까지는 GitHub 의 리다이렉트로도 열리지만, 리다이렉트에 기대는 주소를
스토어 심사 칸에 적지는 않는다.

`LegalUrlTests` 는 호스트를 못 박지 않으므로 이 변경을 막지 않는다. 일부러 그렇게 썼다.

### 5. `app-ads.txt`

`ads/app-ads.txt` 는 **만들어져 있다** (2026-12-23, `pub-5970476518431307`).
`tools/build.py` 가 사이트 뿌리로 옮긴다.

### 네 번째 칸에 대해 — 확인한 것과 확인 못 한 것

업계에서 흔히 쓰는 형태는 네 칸이다:

    google.com, pub-…, DIRECT, f08c47fec0942fa0

그런데 **AdMob 공식 도움말의 예시에는 네 번째 칸이 없다.** 원문 그대로:

> `google.com, pub-0000000000000000, DIRECT`

같은 페이지가 다른 거래소 예시에서는 네 번째 칸을 보여주지만
(`greenadexchange.com, 12345, DIRECT, d75815a79`) **그 칸이 무엇인지 설명하지
않고, 구글 줄에 대해서는 아예 언급이 없다.** IAB 명세상 선택 항목이다.

그래서 **문서가 보여주는 세 칸으로 적었다.** 기억에 있는 값을 넣는 것보다
문서에 있는 형태를 쓰는 쪽이 낫다 — 틀리면 광고가 거부되는 파일이고,
`f08c47fec0942fa0` 이 맞다는 근거를 공식 문서에서 찾지 못했다.

**정본은 AdMob UI 다.** Apps → app-ads.txt → 「How to set up app-ads.txt」 가
계정별 코드 조각을 준다. 그것과 이 파일이 다르면 **UI 쪽을 따른다.** **자리표시자가 남아 있으면 빌드가
실패한다** — 파일이 없는 것은 「선언하지 않음」이라 무해하지만, 파일이 있는데 내
ID 가 없으면 「누구에게도 허가하지 않음」이 되어 **내 광고가 거부되기** 때문이다.
반쯤 맞는 것이 없는 것보다 나쁜 자리다.

## 하지 말 것

- **와일드카드 레코드(`*.banggusukgames.com`) 를 만들지 않는다.** GitHub 문서가
  명시적으로 경고한다 — 서브도메인 탈취로 이어진다.
- **`dev-api.portal-war.banggusukgames.com` 을 건드리지 않는다.** 게임 API 가
  그 이름으로 돈다.
- **DNS 쓰기 권한을 외부 서비스에 주지 않는다.** 같은 존에 게임 API 호스트가
  있으므로, 쓰기 권한은 그 호스트를 돌려놓거나 그 이름으로 인증서를 받을 수 있는
  권한과 같다. Zoho 메일을 붙일 때도 같은 이유로 자동 설정을 쓰지 않았다.
