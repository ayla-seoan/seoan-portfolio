import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { CASES, getCase } from "@/content/cases";
import { asset } from "@/lib/site";

export function generateStaticParams() {
  return CASES.map((c) => ({ slug: c.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  const c = getCase(slug);
  return c ? { title: `${c.title} — ${c.subtitle} · 김서안`, description: c.cardLine } : {};
}

const PARTS = [
  ["problem", "문제"],
  ["decision", "내 역할 · 판단"],
  ["process", "과정"],
  ["result", "결과"],
  ["lesson", "배운 점"],
  ["links", "링크"],
] as const;

export default async function CasePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const c = getCase(slug);
  if (!c) notFound();
  const idx = CASES.findIndex((x) => x.slug === slug);
  const prev = CASES[idx - 1];
  const next = CASES[idx + 1];

  return (
    <article>
      <div className="wrap">
        <p className="crumb">
          <Link href="/#projects">← 프로젝트 목록</Link>
        </p>
        <header className="case-head">
          <p className="no">{c.no} · {c.stage}</p>
          <h1>
            {c.title}
            <span>{c.subtitle}</span>
          </h1>
          <dl className="facts">
            <div><dt>기간</dt><dd>{c.period}</dd></div>
            <div><dt>역할</dt><dd>{c.role}</dd></div>
            <div><dt>쓴 도구</dt><dd>{c.tools.join(" · ")}</dd></div>
          </dl>
        </header>
        <div className="cover">
          <img src={asset(c.cover)} alt={`${c.title} 주요 화면 세 가지`} />
        </div>
        <div className="tldr" aria-label="한눈에 보기">
          <div><b>문제</b><p>{c.summary.problem}</p></div>
          <div><b>판단</b><p>{c.summary.decision}</p></div>
          <div><b>결과</b><p>{c.summary.result}</p></div>
        </div>

        <div className="case-grid">
          <nav className="toc" aria-label="케이스 목차">
            {PARTS.map(([id, label], i) => (
              <a key={id} href={`#${id}`}>{i + 1}. {label}</a>
            ))}
          </nav>

          <div>
            <section className="part" id="problem">
              <div className="part-h"><span className="n">01</span><h2>문제</h2></div>
              <p className="who">{c.problem.who}</p>
              <ul className="list">
                {c.problem.situation.map((s) => <li key={s}>{s}</li>)}
              </ul>
              <div className="evidence">
                {c.problem.evidence.map(([v, t]) => (
                  <div key={t}><b>{v}</b><p>{t}</p></div>
                ))}
              </div>
              <p className="note">{c.problem.evidenceNote}</p>
            </section>

            <section className="part" id="decision">
              <div className="part-h"><span className="n">02</span><h2>내 역할 · 판단</h2></div>
              <p className="intro">{c.role}. 무엇을 남기고 무엇을 뺄지는 직접 정했습니다.</p>
              {c.decisions.map((d, i) => (
                <div className="decision" key={d.title}>
                  <h3><small>판단 {i + 1}</small>{d.title}</h3>
                  <p>{d.body}</p>
                  {d.rows && (
                    <dl>
                      {d.rows.map(([k, v]) => (
                        <div key={k}><dt>{k}</dt><dd>{v}</dd></div>
                      ))}
                    </dl>
                  )}
                </div>
              ))}
            </section>

            <section className="part" id="process">
              <div className="part-h"><span className="n">03</span><h2>과정 — AI가 한 것, 내가 결정한 것</h2></div>
              <div className="split">
                <div className="ai">
                  <h3>AI가 한 것</h3>
                  <ul>{c.ai.map((s) => <li key={s}>{s}</li>)}</ul>
                </div>
                <div className="me">
                  <h3>내가 결정한 것</h3>
                  <ul>{c.me.map((s) => <li key={s}>{s}</li>)}</ul>
                </div>
              </div>
              <div className="catch">
                <b>AI 실수를 잡은 사례</b>
                {c.mistakes.map((m) => (
                  <div className="row" key={m.what}>
                    <p className="w" data-k="AI가 틀린 것">{m.what}</p>
                    <p className="f" data-k="확인하고 고친 방법">{m.fix}</p>
                  </div>
                ))}
              </div>
              <div className="gallery">
                {c.gallery.map((g) => (
                  <figure key={g.src}>
                    <img src={asset(g.src)} alt={g.caption} loading="lazy" />
                    <figcaption>{g.caption}</figcaption>
                  </figure>
                ))}
              </div>
            </section>

            <section className="part" id="result">
              <div className="part-h"><span className="n">04</span><h2>결과</h2></div>
              <p className="intro">숫자마다 원자료 위치를 함께 적었습니다. 나빠진 숫자도 그대로 둡니다.</p>
              <div className="metrics">
                {c.metrics.map((m) => (
                  <div className={`metric ${m.tone ?? "plain"}`} key={m.label}>
                    <p className="lb">
                      {m.label}
                      {m.tone === "up" && <i>나아짐</i>}
                      {m.tone === "down" && <i>나빠짐</i>}
                    </p>
                    {m.before ? (
                      <p className="val">
                        <span className="b">{m.before}</span>
                        <span className="to" aria-label="에서">→</span>
                        <span className="a">{m.after}</span>
                      </p>
                    ) : (
                      <p className={`val${m.after.length > 8 ? " text" : ""}`}>{m.after}</p>
                    )}
                    <p>{m.note}</p>
                    <code>{m.source}</code>
                  </div>
                ))}
              </div>
              <div className="notyet">
                <b>아직 측정하지 못한 것</b>
                <p>{c.notYet}</p>
              </div>
              {c.feedback && <p className="feedback">{c.feedback}</p>}
            </section>

            <section className="part" id="lesson">
              <div className="part-h"><span className="n">05</span><h2>배운 점</h2></div>
              <div className="lessons">
                {c.lessons.map((l) => (
                  <div className="lesson" key={l.learned}>
                    <div><b>배운 것</b><p>{l.learned}</p></div>
                    <div><b>그래서 다음에는</b><p>{l.next}</p></div>
                  </div>
                ))}
              </div>
            </section>

            <section className="part" id="links">
              <div className="part-h"><span className="n">06</span><h2>링크</h2></div>
              <div className="links">
                {c.links.map((l) => (
                  <a className="linkbox" href={l.href} key={l.label} target="_blank" rel="noopener noreferrer">
                    <div><b>{l.label}</b><span>{l.note}</span></div>
                    <span className="arrow">↗</span>
                  </a>
                ))}
              </div>
            </section>
          </div>
        </div>

        <nav className="pager" aria-label="다른 케이스">
          {prev ? (
            <Link href={`/cases/${prev.slug}/`}><small>← 이전 케이스</small><b>{prev.title} — {prev.subtitle}</b></Link>
          ) : (
            <Link href="/#projects"><small>← 목록</small><b>프로젝트 목록으로</b></Link>
          )}
          {next ? (
            <Link href={`/cases/${next.slug}/`} className="r"><small>다음 케이스 →</small><b>{next.title} — {next.subtitle}</b></Link>
          ) : (
            <Link href="/#contact" className="r"><small>다음 →</small><b>연락하기</b></Link>
          )}
        </nav>
      </div>
    </article>
  );
}
