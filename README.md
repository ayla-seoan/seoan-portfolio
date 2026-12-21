# 김서안 · PO 포트폴리오

**흩어진 문제를 정책과 지표로 정리하는 PO.** 8년 9개월 동안 카셰어링, 렌탈, 글로벌 iGaming 서비스를 기획하고 운영했습니다. 요즘은 AI로 서비스를 직접 만들고, 잘 됐는지는 숫자로 확인합니다.

| | 주소 |
| --- | --- |
| 사이트 | https://ayla-seoan.github.io/seoan-portfolio/ |
| 케이스 1 | ANI:WHERE 1차: 누구나 등록하는 애니 팝업 지도 (`/cases/aniwhere-1/`) |
| 케이스 2 | ANI:WHERE 2차: 가도 되는지 1분 안에 판단하게 (`/cases/aniwhere-2/`) |
| 케이스 3 | 최종 프로젝트: ANI:WHERE 업데이트, 준비 중(4차) |

## 무엇이 들어 있나

| 파일 | 내용 |
| --- | --- |
| `brand.md` | 한 줄 소개 2안과 고른 것, 저를 설명하는 단어 3개, 대표 역량 3개, 말투 |
| `DESIGN.md` | 색 3개 · 글꼴 · 글자 크기 · 여백 · 하지 말 것 |
| `CLAUDE.md` | AI가 이 저장소에서 매번 읽는 규칙 |
| `docs/역량매트릭스_김서안.md` | 타겟 공고 5개 → 역량 5개 × 증거, ⭕ / △ / ❌ |
| `docs/최종기획_김서안.md` | ❌ 칸을 채우는 최종 프로젝트(ANI:WHERE 업데이트) 1장 |
| `docs/user-test/` | ANI:WHERE 2차 사용자 테스트 34명 정리와 익명 원자료(CSV) |
| `docs/위임로그/김서안.md` | AI에게 맡긴 일 6칸 기록 (목표 · 프롬프트 · 결과 · 검증 · 수정 · 배운 점) |
| `prompts/` | 사이트를 만들 때 쓴 프롬프트 |
| `content/cases.ts` | 케이스 글 (숫자마다 원자료 위치) |
| `qa/shots.py` | 넓은 화면 · 휴대폰 스크린샷 + 가로 넘침 · 깨진 그림 · 콘솔 오류 점검 |

## AI 사용 지도

| 부분 | 만든 도구 | 쓴 프롬프트 · 스킬 | 사람이 결정한 것 |
| --- | --- | --- | --- |
| 첫 화면 | Claude Code | `prompts/01_첫화면.md` | 한 줄 소개, 강점 3개와 근거 숫자, 연락처 범위 |
| 디자인 규칙 | Claude Code | `DESIGN.md` | 색 3개, Pretendard, 나빠진 숫자도 같은 무게로 |
| 케이스 글 | Claude Code + ANI:WHERE 레포 문서 | `prompts/02_케이스.md` | 넣을 숫자 · 뺄 숫자, '아직 측정하지 못한 것' |
| 화면 점검 | Claude Code + Playwright 스크린샷 | `prompts/03_화면점검.md` · `qa/shots.py` | 고칠 곳 5가지와 순서 |
| 사용자 테스트 정리 | Claude Code + 구글 시트(테스트 34명) | `prompts/05_설문정리.md` | 관리자 화면과 같은 '정리' 탭으로 세기, 구간값이라고 밝히기 |
| 역량 매트릭스 · 최종 기획 | Claude Code + 채용 공고 5개 | `prompts/04_매트릭스.md` | ⭕ / △ / ❌ 판정, 최종 프로젝트와 업데이트 순서 |
| 시연 영상 · 목소리 | Playwright 녹화 + edge-tts(음성 합성) | `qa/demo_video.py` | 대본, 장면 순서, 목소리 |
| 배포 | Claude Code + GitHub Pages | `deploy.sh` | 공개 저장소, 키 · 개인정보 없음 확인 |

AI가 틀린 것과 원자료와 맞지 않아 뺀 숫자는 사이트의 **'이 사이트를 만든 방법'**(`/process/`)과 위임 로그에 있습니다.

## 만든 방법

- **Next.js**(App Router) → 정적 내보내기(= 서버 없이 HTML 파일만으로 열리게) → **GitHub Pages** 배포(= 인터넷 주소로 누구나 열 수 있게 올림). `npm run deploy`(`deploy.sh`)가 주소 앞부분을 붙여 다시 만들고 gh-pages 브랜치에 올립니다.
- 같은 코드가 **Vercel**에서도 돕니다. GitHub Pages 는 주소 뒤에 저장소 이름이 붙어서 `NEXT_PUBLIC_BASE_PATH=/seoan-portfolio` 로 맞추고, Vercel 에서는 비워 둡니다.
- 글꼴은 Pretendard(무료) 하나, 색은 3개(`DESIGN.md`).

## 로컬에서 실행하기

```bash
npm install
npm run dev                 # http://localhost:3000
npx next build              # out/ 폴더에 정적 사이트
pip install playwright && python -m playwright install chromium
python qa/shots.py          # 1440px · 390px 스크린샷 + 점검 (qa/shots/)
```

## 안전

- 키나 토큰이 없습니다(정적 사이트라 서버 비밀값을 쓰지 않음).
- 연락처는 이메일과 GitHub만 둡니다. 전화번호, 주소, 생년월일, 다른 사람 실명은 없습니다.
- ANI:WHERE 화면 그림은 본인 서비스의 화면입니다.
