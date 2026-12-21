// 케이스 2개의 글. 모든 케이스를 같은 틀(문제 → 역할·판단 → 과정 → 결과 → 배운 점 → 링크)로 쓴다.
// 숫자는 ANI:WHERE 레포의 원자료(PRD.md · README.md · docs/*.md)에 있는 것만 넣는다. 원자료가 없는 숫자는 넣지 않는다.
import { ANI } from "@/lib/site";

export type Metric = {
  label: string;
  before?: string;
  after: string;
  note: string;
  source: string;
  tone?: "up" | "down" | "plain";
};

export type Decision = { title: string; body: string; rows?: [string, string][] };

export type Case = {
  slug: string;
  no: string;
  stage: string;
  title: string;
  subtitle: string;
  period: string;
  role: string;
  tools: string[];
  cover: string;
  card: string;
  cardLine: string;
  summary: { problem: string; decision: string; result: string };
  problem: { who: string; situation: string[]; evidence: [string, string][]; evidenceNote: string };
  decisions: Decision[];
  ai: string[];
  me: string[];
  mistakes: { what: string; fix: string }[];
  gallery: { src: string; caption: string }[];
  metrics: Metric[];
  notYet: string;
  feedback?: string;
  lessons: { learned: string; next: string }[];
  links: { label: string; href: string; note: string }[];
};

export const CASES: Case[] = [
  {
    slug: "aniwhere-1",
    no: "CASE 01",
    stage: "1차 프로젝트",
    title: "ANI:WHERE 1차",
    subtitle: "누구나 등록하는 애니 팝업 지도",
    period: "2026.10.28 – 11.16 · 3주",
    role: "PO · 혼자 기획하고 만듦",
    tools: ["Claude Code", "Streamlit", "Notion MCP", "구글 시트"],
    cover: "/images/aniwhere-cover1.jpg",
    card: "/images/aniwhere-card1.jpg",
    cardLine: "승인 절차를 빼고, 수정 이력과 되돌리기로 품질을 지켰습니다.",
    summary: {
      problem: "팝업 공지가 X · 인스타그램 · 모음 사이트 · 단톡방에 흩어져 있고, 2~4주면 끝납니다.",
      decision: "등록 승인 절차를 뺐습니다. 대신 수정 이력 · 되돌리기 · 저장 전 검사를 넣었습니다.",
      result: "지도 · 리스트 · 상세 · 등록 4화면을 배포했고, 2차의 출발점이 된 숫자(정보 완결률 70.0%)를 남겼습니다.",
    },
    problem: {
      who: "주말마다 애니메이션 팝업 · 콜라보 카페를 찾아다니는 20~30대 팬",
      situation: [
        "공지는 X(트위터)에, 포스터는 인스타그램에, 목록은 모음 사이트에, 소식은 단톡방에 따로 올라옵니다.",
        "날짜 표기가 '11.1-7', '11/1~11/7'처럼 제각각이고, 주소가 포스터 이미지 안에만 있어 검색이 안 되는 경우가 많았습니다.",
        "팝업은 2~4주면 끝나고 특전은 첫 며칠에 소진됩니다. 하루 늦게 알면 모르는 것과 같았습니다.",
      ],
      evidence: [
        ["80%", "공지 링크가 있는 팝업 111곳 중 정보가 2곳 이상 사이트에 나뉜 비율"],
        ["68%", "공식 공지가 X · 인스타그램에만 있는 비율"],
        ["26일", "팝업 진행 기간 중앙값"],
      ],
      evidenceNote: "모은 팝업 124곳의 실제 공지 링크로 센 숫자입니다 (2차 때 scripts/problem_evidence.py 로 계산, docs/problem-evidence.md).",
    },
    decisions: [
      {
        title: "세 가지 불편 중 '못 찾는다'부터 풀었습니다",
        body: "팬이 말하는 불편은 '어디서 하는지 모른다', '줄이 길다', '후기가 없다' 세 가지였습니다. 줄과 후기는 팝업을 찾은 다음에 생기는 문제이고, 팝업이 한곳에 모여야 풀 수 있습니다. 그래서 흩어진 정보를 모으는 일을 먼저 했습니다.",
      },
      {
        title: "등록 승인 절차를 뺐습니다 (가장 큰 판단)",
        body: "팝업은 몇 주면 끝납니다. 운영자가 승인할 때까지 기다리면 정보가 늦어집니다.",
        rows: [
          ["얻은 것", "공지를 본 사람이 등록하면 바로 지도에 올라갑니다."],
          ["맞바꾼 것", "틀린 정보나 장난 글이 잠깐 올라올 수 있습니다. 알고 받아들인 위험입니다."],
          ["대신 넣은 장치", "고칠 때마다 새 줄로 쌓아(append-only = 지우거나 덮어쓰지 않고 새 줄로만 쌓는 저장 방식) 이전 버전으로 한 번에 되돌리기 · 저장 전 검사(날짜 역전 · 끝난 행사 · 주소 없음 · 중복) · 전화번호 · 이메일 · 계좌 · 주민번호 · 카드번호 저장 차단"],
        ],
      },
      {
        title: "사람이 할 일은 체크 하나로 줄였습니다",
        body: "AI가 매주 모은 팝업은 Notion 표에 쌓이고, 사람이 '검토 완료'로 바꾼 행만 앱으로 넘어갑니다. 같은 작품 · 겹치는 기간 · 가까운 위치면 새로 만들지 않고 기존 팝업에 합칩니다.",
      },
    ],
    ai: [
      "Streamlit(= 파이썬으로 웹 화면을 빠르게 만드는 도구)으로 리스트 · 지도 · 상세 · 등록 화면 코드 작성",
      "공지 글을 붙여 넣으면 작품 · 기간 · 주소 · 특전 칸을 채우는 규칙 작성",
      "매주 월요일 팝업 정보를 모아 Notion에 쌓는 예약 작업 (Notion MCP = AI가 노션을 읽고 쓰게 이어 주는 연결 통로)",
    ],
    me: [
      "승인 절차를 빼고, 그 대신 넣을 장치 세 가지",
      "저장하지 않을 개인정보 다섯 가지",
      "앱으로 넘길 조건('검토 완료')과 같은 팝업으로 볼 기준",
      "화면 순서: 리스트 → 지도 → 상세 → 등록",
    ],
    mistakes: [
      {
        what: "공지의 '11.1-7'을 AI가 11월 1일 ~ 11월 30일로 읽었습니다.",
        fix: "프롬프트에 날짜 표기 예시 3개를 넣어 새 버전(v1 → v2)으로 바꾸고, 같은 유형 5건이 모두 맞게 읽히는지 확인했습니다.",
      },
    ],
    gallery: [
      { src: "/images/aniwhere-d2-1.jpg", caption: "북마크한 팝업이 내 캘린더의 막대가 됩니다" },
      { src: "/images/aniwhere-d2-2.jpg", caption: "공지를 붙여 넣으면 칸이 채워집니다. 못 읽은 칸은 비워 둡니다" },
      { src: "/images/aniwhere-d2-3.jpg", caption: "고친 내용은 새 기록으로 쌓이고, 이전 버전으로 돌아갈 수 있습니다" },
    ],
    metrics: [
      {
        label: "방문 전 정보 완결률",
        after: "70.0%",
        note: "기간 · 주소 · 좌표 · 참고 링크 · 포스터가 모두 있는 팝업 비율 (1차 데이터 60건). 2차의 출발점이 된 숫자입니다.",
        source: "data/cafes.json → scripts/metrics_snapshot.py",
        tone: "plain",
      },
      {
        label: "공지 → 칸 채우기 (1차 규칙)",
        after: "지역 57% · 카페명 100%",
        note: "사람이 정답을 적은 공지 14건으로 잰 값. 모든 공지에 '확인 필요'를 붙여서(10건 중 10건) 경고가 의미 없었습니다.",
        source: "samples/notice_eval.jsonl → docs/notice-eval.md",
        tone: "plain",
      },
      {
        label: "배포한 것",
        after: "화면 4개 + 간편등록 + 되돌리기",
        note: "ani-where.streamlit.app 에 배포(= 인터넷 주소로 누구나 열 수 있게 올림). 매주 월요일 Notion → 앱 자동 반영, 포스터 32장.",
        source: "README.md '1차 프로젝트'",
        tone: "plain",
      },
    ],
    notYet:
      "등록 시간 · 등록 완료율 · 만족도는 실측하지 못했습니다. 1차 발표에서 A/B 결과로 보여 준 숫자(30명)는 참가자 원자료가 남아 있지 않아 이 케이스에서 뺐습니다. 실사용자 측정은 최종 프로젝트에서 합니다.",
    feedback: "1차 피드백: 승인제를 뺀 대신 입력 검증 · 개인정보 차단 · 되돌리기로 품질을 지킨 판단이 일관된다는 평가를 받았습니다.",
    lessons: [
      {
        learned: "지표를 정의만 하고 재는 장치를 만들지 않으면 숫자가 남지 않습니다.",
        next: "2차에서는 1일차에 지표와 재는 방법(원자료 + 다시 재는 명령)부터 정했습니다.",
      },
      {
        learned: "로그인이 없으니 누가 고쳤는지 접속 IP로 만든 닉네임으로만 구분됐습니다.",
        next: "2차에서 카카오 · 네이버 간편 가입을 넣었습니다. 비밀번호 · 이메일은 받지 않습니다.",
      },
    ],
    links: [
      { label: "GitHub", href: `${ANI.repo}#1차-프로젝트-2026-10-28--11-16`, note: "코드와 1차 정리" },
      { label: "Streamlit 앱", href: ANI.app, note: "1차부터 운영한 앱 (잠들어 있으면 깨우는 데 30초쯤 걸려요)" },
      { label: "AI 실수 기록", href: `${ANI.repo}/blob/main/docs/ai-mistakes.md`, note: "AI가 틀린 것과 고친 방법" },
    ],
  },
  {
    slug: "aniwhere-2",
    no: "CASE 02",
    stage: "2차 프로젝트",
    title: "ANI:WHERE 2차",
    subtitle: "가도 되는지 1분 안에 판단하게",
    period: "2026.11.17 – 12.01 · 2주",
    role: "PO · 혼자 기획하고 만듦",
    tools: ["Claude Code · 서브에이전트", "Supabase", "Next.js · Vercel", "Playwright", "n8n"],
    cover: "/images/aniwhere-cover.jpg",
    card: "/images/aniwhere-cover.jpg",
    cardLine: "북극성 지표 하나를 정하고 70.0% → 85.4%로 올렸습니다.",
    summary: {
      problem: "가기 전에 필요한 정보가 30% 빠져 있었고, 원하는 팝업을 찾으려면 필터를 여러 번 만져야 했습니다.",
      decision: "북극성 지표 하나(방문 전 정보 완결률)를 정하고, 할 일 9개를 그 지표로 줄 세웠습니다.",
      result: "완결률 70.0% → 85.4%(목표 85%), 물어보기 검색 정확도 92% → 100%. 실사용자 검증은 아직 비어 있습니다.",
    },
    problem: {
      who: "같은 팬. 이번에는 팝업을 찾은 다음, '가도 되는지' 정하는 순간에 집중했습니다.",
      situation: [
        "\"이번 주말 성수 쪽 팝업 있나?\" — 날짜와 지역으로 찾고 싶습니다. 1차에서는 날짜 · 지역 필터를 따로 골라야 했습니다.",
        "\"주술회전 팝업 아직 해?\" — 작품으로 찾고, 끝났는지 알고 싶습니다.",
        "가기 전에 기간 · 위치 · 특전 · 공식 공지를 한 번에 보고 판단하고 싶습니다. 그런데 1차 데이터의 30%는 이 중 하나가 빠져 있었습니다.",
      ],
      evidence: [
        ["30%", "1차 데이터 60건 중 기간 · 주소 · 좌표 · 참고 링크 · 포스터 중 하나라도 빠진 팝업"],
        ["2.2곳", "팝업 하나의 정보가 나뉘어 있는 사이트 수 (평균)"],
        ["16%", "모음 사이트에만 있고 공식 출처가 없는 팝업"],
      ],
      evidenceNote: "1차 피드백 '문제 정의에 근거를 보태라'를 받고 실제 공지 링크로 셌습니다 (docs/problem-evidence.md). 우리가 모은 팝업 기준이라 치우침이 있을 수 있습니다.",
    },
    decisions: [
      {
        title: "북극성 지표를 하나만 골랐습니다",
        body: "'방문 전 정보 완결률' = 기간 · 주소 · 좌표 · 참고 링크 · 포스터가 모두 있는 팝업의 비율. 사용자가 '가도 되는지'를 앱 안에서 끝낼 수 있는지를 가장 직접 보여 주는 숫자라서 골랐습니다. 목표는 70% → 85%로 1일차에 정했습니다.",
      },
      {
        title: "할 일 9개를 한 가지 기준으로 줄 세웠습니다",
        body: "기준: (이 문제를 겪는 사용자 비율 × 해결 정도) ÷ 만드는 데 드는 날.",
        rows: [
          ["먼저 (Must)", "지표 화면(/stats) · 커밋 전 자동 검사 · Notion 매일 수집 — 잴 수 없으면 나아졌다고 말할 수 없어서"],
          ["다음 (Should)", "말로 묻는 검색(물어보기) · 자동 테스트 · 데이터베이스 이전 · 간편 로그인"],
          ["여유가 되면 (Could)", "운영자용 주간 브리핑 메일"],
        ],
      },
      {
        title: "뺀 것과 이유",
        body: "5일 안에 '찾기 → 판단 → 저장' 흐름 하나를 단단하게 하려고 아래는 뺐습니다.",
        rows: [
          ["메일 · 푸시 알림", "이메일 · 전화번호를 저장하지 않는다는 원칙. 알림은 앱 안의 종 아이콘으로만 보냅니다."],
          ["예약 · 결제 · 굿즈 재고", "주최 측 시스템의 영역입니다. 공식 공지 링크로 보냅니다."],
          ["해외 팝업", "사용자 대부분이 국내 팝업에 갑니다."],
        ],
      },
      {
        title: "도중에 바꾼 결정",
        body: "처음 계획을 지키는 것보다 근거가 생기면 바꾸는 쪽을 택했습니다.",
        rows: [
          ["로그인: 뺌 → 넣음", "'기기를 바꾸면 북마크가 사라진다'는 문제가 나와 카카오 · 네이버 간편 가입을 넣었습니다. 비밀번호 · 이메일은 받지 않습니다."],
          ["만 14세 미만 가입 차단", "법정대리인 동의 절차가 없으면 받지 않는 것이 유일한 합법적 방법이라 필수 확인 체크를 넣었습니다. 거짓 체크는 못 막는다는 한계를 문서에 적었습니다."],
          ["공지 칸 채우기: AI → 규칙", "비용이 들지 않고 없는 값을 지어내지 않습니다. 대신 카페명 정확도가 100% → 71%로 떨어지는 것을 맞바꿨습니다."],
        ],
      },
    ],
    ai: [
      "데이터를 Supabase(= 인터넷에 있는 데이터베이스)로 옮기고 RLS(= 누가 어떤 줄을 읽고 쓸지 데이터베이스가 직접 지키는 잠금) 설정 — 서브에이전트(= 일을 나눠 맡는 보조 AI)에게 맡김",
      "말로 묻는 검색 '물어보기': RAG(= 모아 둔 팝업에서 먼저 찾고, 찾은 것만 근거로 AI가 답하는 방식) 검색 규칙과 답 프롬프트",
      "자동 테스트 14개 (사람이 누르는 순서대로 화면을 자동으로 눌러 보는 시험), 폰에 앱처럼 설치되는 공개 웹(Next.js · PWA), 행사 조회 MCP 서버",
      "커밋 전 검사 훅(= 저장 직전에 자동으로 도는 검사): 키 · 개인정보 · 프롬프트 덮어쓰기를 막음",
    ],
    me: [
      "북극성 지표의 정의와 비교 기준 시점",
      "물어보기 원칙: 후보 팝업만 근거로 답하고, 없으면 없다고 말하고, 건수는 AI가 아니라 규칙으로 센다",
      "회원만 쓰기 · 일반 회원은 삭제 '요청'만 · 관리자 1명",
      "날짜를 못 읽어도 버리지 않고 '기간 확인 필요' + 원문으로 남기기",
      "예외 상황 19가지를 정리하고, 그중 시연할 2가지(검색 결과 0건 · 리뷰에 전화번호)",
    ],
    mistakes: [
      {
        what: "관리자 '사용자 테스트' 탭이 구글 시트의 모든 줄을 실측처럼 셌습니다. 손으로 넣은 줄과 폼이 찍을 수 없는 미래 시각 응답까지 들어가 있었습니다.",
        fix: "구글 폼 응답 탭에 있고 받은 시각이 확인된 응답만 세도록 바꿨습니다. 49명이 0명이 됐고, 그 0명을 그대로 공개했습니다.",
      },
      {
        what: "README에 '공지 칸 채우기 = OpenAI'라고 적혀 있었는데, 실제 코드는 규칙 기반이었습니다.",
        fix: "코드와 실행 기록을 대조해 문서를 고치고, 실제로 쓰는 1차 · 2차 규칙을 같은 정답 세트로 비교했습니다.",
      },
    ],
    gallery: [
      { src: "/images/aniwhere-d1-1.jpg", caption: "검색어 · 지역 · 진행 여부 · 날짜를 한 번에 겁니다" },
      { src: "/images/aniwhere-d1-2.jpg", caption: "'이번 주말 홍대 팝업'처럼 말로 물으면 모아 둔 팝업 안에서만 답합니다" },
      { src: "/images/aniwhere-d1-3.jpg", caption: "위치 · 기간 · 남은 날 · 특전을 한 화면에서 보고 판단합니다" },
    ],
    metrics: [
      {
        label: "방문 전 정보 완결률 (북극성)",
        before: "70.0%",
        after: "85.4%",
        note: "60건 → 123건 기준. 목표 85% 달성. 매일 Notion 자동 수집과 사람의 수정이 함께 올린 값입니다.",
        source: "data/cafes.json → scripts/metrics_snapshot.py",
        tone: "up",
      },
      {
        label: "물어보기 검색 정확도",
        before: "92%",
        after: "100%",
        note: "24문항 → 43문항. 평가 세트를 보며 규칙을 고쳤기 때문에, 새로 받은 질문으로 다시 재야 하는 숫자입니다.",
        source: "samples/ask_eval.jsonl → docs/ask-eval.md",
        tone: "up",
      },
      {
        label: "공지 칸 채우기: 지역 인식",
        before: "57%",
        after: "93%",
        note: "잘못된 '확인 필요' 경고도 10건 중 10건 → 2건으로 줄었습니다.",
        source: "docs/notice-eval.md (정답 14건)",
        tone: "up",
      },
      {
        label: "공지 칸 채우기: 카페명 인식",
        before: "100%",
        after: "71%",
        note: "AI 대신 규칙으로 바꾸며 나빠진 숫자입니다. 까다로운 공지 4건 중 1건도 놓칩니다. 다음 개선 거리로 남겼습니다.",
        source: "docs/notice-eval.md",
        tone: "down",
      },
      {
        label: "안정성",
        after: "자동 테스트 14개 통과",
        note: "MCP 서버 확인 9/9. 데이터베이스를 옮겨 다시 배포해도 리뷰 · 북마크가 남습니다 (1차는 재배포 때 초기화).",
        source: "tests/e2e · docs/qa-results.md",
        tone: "plain",
      },
    ],
    notYet:
      "실사용자 과업 성공률과 평소 방법 대비 시간 비교(A/B)는 아직 측정하지 못했습니다. 검증된 응답이 0명입니다. 이 빈칸을 최종 프로젝트에서 채웁니다.",
    feedback: "1차 피드백 '실측이라면 참가자 · 측정 방법 · 원자료를 함께 공개'를 받고, 모든 지표 옆에 원자료와 다시 재는 명령을 붙였습니다.",
    lessons: [
      {
        learned: "숫자는 원자료와 다시 재는 방법이 함께 있어야 믿을 수 있습니다.",
        next: "지표마다 원자료 파일과 다시 재는 명령을 붙였고, 사용자 테스트는 확인된 응답만 셉니다.",
      },
      {
        learned: "AI는 빈칸을 그럴듯하게 채웁니다. 문서도 AI가 만든 결과물입니다.",
        next: "AI가 틀린 것을 61건 기록했고, 문서의 숫자는 코드 · 실행 기록과 대조한 뒤에 씁니다.",
      },
      {
        learned: "데이터 품질은 올렸지만, 실제 팬이 더 빨리 찾는지는 아직 모릅니다.",
        next: "다음 3주는 실사용자를 모아 A/B로 재고, 그 결과로 두 번 고칩니다.",
      },
    ],
    links: [
      { label: "공개 웹", href: ANI.web, note: "폰에 설치되는 웹 (Next.js · Vercel)" },
      { label: "GitHub", href: `${ANI.repo}#2차-프로젝트-po-2026-11-17-`, note: "코드 · 지표 · 원자료" },
      { label: "PRD", href: `${ANI.repo}/blob/main/PRD.md`, note: "문제 · 지표 · 우선순위 · 뺀 것" },
      { label: "위임 로그", href: `${ANI.repo}/blob/main/docs/%EC%9C%84%EC%9E%84%EB%A1%9C%EA%B7%B8`, note: "AI에게 맡긴 일과 내가 정한 것" },
    ],
  },
];

export const getCase = (slug: string) => CASES.find((c) => c.slug === slug);
