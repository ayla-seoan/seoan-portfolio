#!/usr/bin/env bash
# GitHub Pages 배포: 주소 앞부분(/seoan-portfolio)을 붙여 만든 out/ 폴더를 gh-pages 브랜치에 올린다.
set -euo pipefail
cd "$(dirname "$0")"
# Windows Git Bash 가 /seoan-portfolio 를 C:/Program Files/Git/... 로 바꾸지 않게
export MSYS_NO_PATHCONV=1 MSYS2_ENV_CONV_EXCL="NEXT_PUBLIC_BASE_PATH"
NEXT_PUBLIC_BASE_PATH=/seoan-portfolio npx next build
touch out/.nojekyll
REMOTE=$(git remote get-url origin)
cd out
rm -rf .git
git init -q -b gh-pages
git add -A
git -c user.name="$(git -C .. config user.name)" -c user.email="$(git -C .. config user.email)" commit -q -m "deploy $(date +%F_%H%M)"
git push -f -q "$REMOTE" gh-pages
rm -rf .git
echo "배포 완료 → https://ayla-seoan.github.io/seoan-portfolio/"
