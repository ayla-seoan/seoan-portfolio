// 사이트 전체에서 쓰는 주소 · 연락처. 연락처는 이메일 · GitHub 만 둔다 (전화번호 · 집 주소 넣지 않음). 노션 · CV 는 경력 칸의 '자세히' 링크로만 쓴다.
export const BASE = process.env.NEXT_PUBLIC_BASE_PATH || "";
export const asset = (p: string) => `${BASE}${p}`;

export const CONTACT = {
  email: "tjtek888@gmail.com",
  github: "https://github.com/ayla-seoan",
  notion: "https://aylakor.notion.site/",
  cv: "https://aylakor.notion.site/SeoAn-CV-1575f77c2b7c40c3884c7464c2ce0ce7",
};

export const REPO = "https://github.com/ayla-seoan/seoan-portfolio";
export const ANI = {
  repo: "https://github.com/ayla-seoan/ANI-WHERE",
  web: "https://ani-where.vercel.app",
  app: "https://ani-where.streamlit.app",
};
