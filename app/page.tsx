import Link from "next/link";
import { CASES } from "@/content/cases";
import { asset, CONTACT } from "@/lib/site";

// 첫 화면: 채용 담당자가 30초 안에 '누구 · 어떤 직군 · 무엇을 잘하는지'를 보게 한다.
const STRENGTHS = [
  {
    n: "01",
    title: "문제 정의와 지표 설계",
    body: "고칠 문제를 하나로 좁힌 뒤, 잴 수 있는 지표를 붙입니다.",
    proof: <>ANI:WHERE 북극성 지표 <b>70.0% → 85.4%</b></>,
  },
  {
    n: "02",
    title: "예외를 정책으로",
    body: "생길 수 있는 예외를 먼저 적어 두고 정책과 화면으로 막습니다.",
    proof: <>예외 <b>19가지</b>를 정책으로 · 개인정보 <b>5종</b> 저장 차단</>,
  },
  {
    n: "03",
    title: "AI로 만들고 원자료로 확인",
    body: "코드와 초안은 AI에게 맡기되, 숫자는 제가 원자료와 맞춰 봅니다.",
    proof: <>Claude Code로 서비스 <b>2번 배포</b> · AI 실수 <b>61건</b> 기록</>,
  },
];

const TOOLS = [
  { h: "기획 · 운영", items: ["PRD · 지표 정의", "구글 시트 · n8n", "Notion MCP"] },
  { h: "만들기", items: ["Claude Code", "서브에이전트 · 훅 · 스킬", "MCP 서버"], ai: true },
  { h: "서비스", items: ["Next.js · Vercel", "Streamlit", "Supabase"] },
  { h: "확인", items: ["Playwright 자동 테스트", "원자료 + 다시 재는 명령"] },
];

export default function Home() {
  return (
    <>
      <section className="hero" aria-labelledby="hero-title">
        <div className="wrap">
          <span className="role">PO · 서비스 기획</span>
          <h1 id="hero-title">
            흩어진 문제를 <em>정책과 지표</em>로 정리하는 PO, 김서안입니다
          </h1>
          <p className="lead">
            애니 팝업 지도 ANI:WHERE를 혼자 기획하고 만들어 두 번 배포했습니다. AI로 직접 만들고, 잘 됐는지는 숫자로 확인합니다.
          </p>
          <div className="actions">
            <Link href="/#projects" className="btn primary">
              프로젝트 보기 <span className="arrow">→</span>
            </Link>
            <a href={`mailto:${CONTACT.email}`} className="btn ghost">
              이메일 보내기
            </a>
          </div>

          <div className="strengths" aria-label="대표 역량 3가지">
            {STRENGTHS.map((s) => (
              <div className="strength" key={s.n}>
                <span className="n">{s.n}</span>
                <h3>{s.title}</h3>
                <p>{s.body}</p>
                <p className="proof">{s.proof}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="sec" id="projects" aria-labelledby="projects-title">
        <div className="wrap">
          <p className="eyebrow">PROJECTS</p>
          <h2 className="h2" id="projects-title">프로젝트</h2>
          <p className="lead">프로젝트마다 문제, 판단, 과정, 결과, 배운 점 순서로 정리했습니다. 숫자는 원자료가 남아 있는 것만 씁니다.</p>
          <div className="cards">
            {CASES.map((c) => (
              <Link href={`/cases/${c.slug}/`} className="card" key={c.slug}>
                <div className="thumb">
                  <img src={asset(c.card)} alt={`${c.title} 화면`} loading="lazy" />
                </div>
                <div className="body">
                  <span className="meta">{c.no} · {c.stage}</span>
                  <h3>
                    {c.title}
                    <span>{c.subtitle}</span>
                  </h3>
                  <p>{c.cardLine}</p>
                  <span className="go">
                    케이스 보기 <span className="arrow">→</span>
                  </span>
                </div>
              </Link>
            ))}
            <div className="card locked" aria-label="최종 프로젝트, 준비 중">
              <div className="thumb">
                <b>준비 중 · 4차에 채웁니다</b>
              </div>
              <div className="body">
                <span className="meta">CASE 03 · 최종 프로젝트</span>
                <h3>
                  준비 중
                  <span>ANI:WHERE 업데이트 · 4차에 3주 동안</span>
                </h3>
                <p>사용자 테스트에서 나온 막힌 곳과 바라는 점으로 ANI:WHERE를 업데이트하고, 출시 전후 숫자를 같은 틀로 이 자리에 넣습니다.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="sec" id="about" aria-labelledby="about-title">
        <div className="wrap">
          <p className="eyebrow">ABOUT</p>
          <h2 className="h2" id="about-title">일하는 방식</h2>
          <div className="about">
            <div className="text">
              <p>
                저는 무엇을 만들지보다 <b>무엇을 포기할지</b>를 먼저 정합니다. ANI:WHERE 1차에서는 등록 승인 절차를 빼는 대신 수정 이력과 되돌리기를 넣었고, 2차에서는 할 일 9개의 순서를 '사용자 비율 × 해결 정도 ÷ 드는 날'로 매겼습니다.
              </p>
              <p>
                코드와 초안은 AI에게 맡기고, <b>숫자는 제가 원자료와 맞춰 봅니다</b>. 맞춰 보지 못한 숫자는 쓰지 않습니다. 빈칸이면 빈칸이라고 적어 둡니다.
              </p>
              <div className="rules" aria-label="AI를 쓰는 규칙">
                <p className="rule"><span className="n">1</span>지켜야 할 규칙은 CLAUDE.md에 적어 AI가 매번 읽게 합니다.</p>
                <p className="rule"><span className="n">2</span>AI가 만든 결과는 자동 테스트와 원자료로 확인합니다.</p>
                <p className="rule"><span className="n">3</span>AI가 틀리면 한 줄씩 적어 두고, 다시 틀리지 않게 규칙을 고칩니다.</p>
              </div>
            </div>
            <div className="tools">
              {TOOLS.map((t) => (
                <div className="tool" key={t.h}>
                  <h4>{t.h}</h4>
                  <ul>
                    {t.items.map((i) => (
                      <li key={i} className={t.ai ? "ai" : undefined}>{i}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      <section className="sec" id="contact" aria-labelledby="contact-title">
        <div className="wrap">
          <div className="contact">
            <div>
              <p className="eyebrow">CONTACT</p>
              <h2 id="contact-title">함께 풀 문제가 있다면 연락 주세요</h2>
              <p>PO, PM, 서비스 기획 자리를 찾고 있습니다. 서울·경기라면 바로 일을 시작할 수 있습니다.</p>
            </div>
            <div className="contact-links">
              <a href={`mailto:${CONTACT.email}`}>이메일 <span>{CONTACT.email}</span></a>
              <a href={CONTACT.github} target="_blank" rel="noopener noreferrer">GitHub <span>ayla-seoan</span></a>
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
