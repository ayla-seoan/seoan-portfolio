# 김서안 · PO 포트폴리오

**흩어진 문제를 정책과 지표로 정리하는 PO.** 애니 팝업 지도 ANI:WHERE를 혼자 기획하고 만들어 두 번 배포했습니다. AI로 직접 만들고, 잘 됐는지는 숫자로 확인합니다.

| | 주소 |
| --- | --- |
| 사이트 | https://ayla-seoan.github.io/seoan-portfolio/ |
| 케이스 1 | ANI:WHERE 1차: 누구나 등록하는 애니 팝업 지도 (`/cases/aniwhere-1/`) |
| 케이스 2 | ANI:WHERE 2차: 가도 되는지 1분 안에 판단하게 (`/cases/aniwhere-2/`) |
| 케이스 3 | 최종 프로젝트: ANI:WHERE 업데이트, 준비 중(4차) |

## 무엇이 들어 있나

| 파일 | 내용 |
| --- | --- |
| `docs/위임로그/김서안.md` | AI에게 맡긴 일 6칸 기록 (목표 · 프롬프트 · 결과 · 검증 · 수정 · 배운 점) |
| `docs/발표대본_김서안.md` | 3차 발표 영상 대본 |
| `app/` · `content/` · `lib/` | 사이트 코드와 케이스 글 (숫자마다 원자료 위치) |
| `deploy.sh` | GitHub Pages 배포 |

AI가 틀린 것과 원자료와 맞지 않아 뺀 숫자는 사이트의 **'이 사이트를 만든 방법'**(`/process/`)과 위임 로그에 있습니다.

## 만든 방법

- **Next.js**(App Router) → 정적 내보내기(= 서버 없이 HTML 파일만으로 열리게) → **GitHub Pages** 배포. `npm run deploy`(`deploy.sh`)가 주소 앞부분을 붙여 다시 만들고 gh-pages 브랜치에 올립니다.
- 같은 코드가 **Vercel**에서도 돕니다. GitHub Pages 는 주소 뒤에 저장소 이름이 붙어서 `NEXT_PUBLIC_BASE_PATH=/seoan-portfolio` 로 맞추고, Vercel 에서는 비워 둡니다.

## 로컬에서 실행하기

```bash
npm install
npm run dev                 # http://localhost:3000
npx next build              # out/ 폴더에 정적 사이트
```

## 안전

- 키나 토큰이 없습니다(정적 사이트라 서버 비밀값을 쓰지 않음).
- 연락처는 이메일과 GitHub만 둡니다. 전화번호, 주소, 생년월일, 다른 사람 실명은 없습니다.
- ANI:WHERE 화면 그림은 본인 서비스의 화면입니다.
