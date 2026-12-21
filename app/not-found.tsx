import Link from "next/link";

export default function NotFound() {
  return (
    <div className="wrap nf">
      <b>404</b>
      <h1>찾는 페이지가 없어요</h1>
      <p className="muted">주소가 바뀌었거나 잘못 입력됐을 수 있어요.</p>
      <Link href="/" className="btn primary">첫 화면으로 <span className="arrow">→</span></Link>
    </div>
  );
}
