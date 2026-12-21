// 정적 사이트로 내보낸다 (= 서버 없이 HTML 파일만으로 열리게).
// GitHub Pages 는 주소 뒤에 저장소 이름이 붙어서 NEXT_PUBLIC_BASE_PATH 로 맞춘다. Vercel 에서는 비워 둔다.
const base = process.env.NEXT_PUBLIC_BASE_PATH || "";

/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "export",
  basePath: base,
  trailingSlash: true,
  images: { unoptimized: true },
};

export default nextConfig;
