# 평일 다이어트 체크

평일 물 1.5L · 세 끼 · 5분 운동을 하루 단위로 체크하는 개인용 웹앱입니다.

- 주소: <https://ynmc80.github.io/diet/>
- 기록은 서버로 보내지 않고 그 기기의 브라우저(localStorage)에만 날짜별로 저장됩니다.
- 검색에 잡히지 않도록 `noindex, nofollow` 를 넣었습니다.

## 휴대폰 홈 화면에 추가

**Android (Chrome)**
1. <https://ynmc80.github.io/diet/> 를 엽니다.
2. 오른쪽 위 `⋮` → **앱 설치** 또는 **홈 화면에 추가**.
3. 확인을 누르면 바탕화면에 물방울 아이콘이 생기고, 주소창 없이 앱처럼 열립니다.

**iPhone (Safari)**
1. Safari 로 주소를 엽니다.
2. 아래 **공유** 버튼 → **홈 화면에 추가**.

## 구성

| 파일 | 역할 |
| --- | --- |
| `index.html` | 앱 본체 (한 파일, 외부 라이브러리 없음) |
| `manifest.webmanifest` | 이름·아이콘·standalone 표시 설정 |
| `sw.js` | 오프라인에서도 열리게 하는 최소 서비스 워커 |
| `icon.svg`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `icon-180.png` | 아이콘 |
| `build_icons.py` | 아이콘 PNG 생성 스크립트 |

## 운동 영상

- 스트레칭 — https://www.youtube.com/watch?v=oi7AxHKsM-M
- 근력 — https://www.youtube.com/watch?v=aKzE3NNFEi4
- 전신 — https://www.youtube.com/watch?v=TtAD5B0_nes

링크는 `target="_blank" rel="noopener noreferrer"` 로 새 창에서 열립니다.
