import type { Metadata, Viewport } from "next";
import Link from "next/link";
import "./globals.css";
import { CONTACT } from "@/lib/site";

export const metadata: Metadata = {
  title: "김서안 · PO 포트폴리오",
  description: "흩어진 문제를 정책과 지표로 정리하는 PO, 김서안의 포트폴리오. ANI:WHERE 1차·2차 케이스와 8년 9개월 동안의 서비스 기획 경력.",
  openGraph: {
    title: "김서안 · PO 포트폴리오",
    description: "흩어진 문제를 정책과 지표로 정리하는 PO",
    type: "website",
  },
};

export const viewport: Viewport = { width: "device-width", initialScale: 1, themeColor: "#ffffff" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ko">
      <body>
        <a className="skip" href="#main">본문으로 건너뛰기</a>
        <header className="hdr">
          <div className="wrap">
            <Link href="/" className="brand" aria-label="김서안 포트폴리오 첫 화면">
              <i aria-hidden="true" />김서안
            </Link>
            <nav className="nav" aria-label="주요 메뉴">
              <Link href="/#projects">프로젝트</Link>
              <Link href="/#career">경력</Link>
              <Link href="/#about">소개</Link>
              <Link href="/#contact" className="cta">연락하기</Link>
            </nav>
          </div>
        </header>
        <main id="main">{children}</main>
        <footer className="ftr">
          <div className="wrap">
            <span>© 2026 김서안 · {CONTACT.email}</span>
            <span>
              <Link href="/process/">이 사이트를 만든 방법</Link>
            </span>
          </div>
        </footer>
      </body>
    </html>
  );
}
