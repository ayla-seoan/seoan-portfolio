import type { Metadata } from "next";
import Link from "next/link";
import { AI_CATCHES, AI_MAP, SCREEN_FIXES } from "@/content/process";
import { REPO } from "@/lib/site";

export const metadata: Metadata = {
  title: "이 사이트를 만든 방법 · 김서안",
  description: "AI 사용 지도, 스크린샷으로 찾아 고친 것, AI 실수를 잡은 사례",
};

export default function Process() {
  return (
    <div className="wrap">
      <p className="crumb"><Link href="/">← 첫 화면</Link></p>
      <header className="case-head">
        <p className="no">HOW THIS SITE WAS MADE</p>
        <h1>
          이 사이트를 만든 방법
          <span>AI에게 맡긴 것과 제가 정한 것</span>
        </h1>
      </header>

      <section className="part" style={{ paddingTop: 0 }}>
        <div className="part-h"><span className="n">01</span><h2>AI 사용 지도</h2></div>
        <p className="intro">
          코드는 Claude Code가 썼습니다. 지킬 규칙은 저장소의 CLAUDE.md에 적어 AI가 매번 읽게 했고, 쓴 프롬프트는 prompts 폴더에 모아 뒀습니다.
        </p>
        <div className="table-wrap">
          <table className="table">
            <thead>
              <tr><th>부분</th><th>만든 도구</th><th>쓴 프롬프트 · 파일</th><th>사람이 결정한 것</th></tr>
            </thead>
            <tbody>
              {AI_MAP.map(([a, b, c, d]) => (
                <tr key={a}><td>{a}</td><td>{b}</td><td><code>{c}</code></td><td>{d}</td></tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {SCREEN_FIXES.length > 0 && (
        <section className="part">
          <div className="part-h"><span className="n">02</span><h2>스크린샷으로 찾아 고친 것</h2></div>
          <p className="intro">넓은 화면(1440px)과 휴대폰(390px) 화면을 자동으로 찍어 보면서 고쳤습니다.</p>
          <div className="catch">
            {SCREEN_FIXES.map((f) => (
              <div className="row" key={f.what}>
                <p className="w" data-k="찾은 것"><b>{f.what}</b> — {f.found}</p>
                <p className="f" data-k="고친 방법">{f.fix}</p>
              </div>
            ))}
          </div>
        </section>
      )}

      <section className="part">
        <div className="part-h"><span className="n">{SCREEN_FIXES.length > 0 ? "03" : "02"}</span><h2>숫자를 원자료와 맞춰 본 사례</h2></div>
        <p className="intro">케이스에 넣을 숫자는 하나씩 원자료와 맞춰 봤고, 맞지 않으면 뺐습니다.</p>
        <div className="catch">
          {AI_CATCHES.map((f) => (
            <div className="row" key={f.what}>
              <p className="w" data-k="찾은 것"><b>{f.what}</b> — {f.found}</p>
              <p className="f" data-k="고친 방법">{f.fix}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="part">
        <div className="links">
          <a className="linkbox" href={REPO} target="_blank" rel="noopener noreferrer">
            <div><b>GitHub 저장소</b><span>코드, README, DESIGN.md, 위임 로그</span></div>
            <span className="arrow">↗</span>
          </a>
          <Link className="linkbox" href="/#projects">
            <div><b>케이스 보러 가기</b><span>ANI:WHERE 1차 · 2차</span></div>
            <span className="arrow">→</span>
          </Link>
        </div>
      </section>
    </div>
  );
}
