#!/usr/bin/env bash
# GitHub Pages 배포: 주소 앞부분(/seoan-portfolio)을 붙여 만든 out/ 폴더를 gh-pages 브랜치에 올린다.
set -euo pipefail
cd "$(dirname "$0")"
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
