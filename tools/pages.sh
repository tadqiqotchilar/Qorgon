#!/usr/bin/env bash
# O'yinni yig'ib, GitHub Pages'ga joylaydi: bash tools/pages.sh
# gh-pages tarmog'ida faqat oxirgi yig'ma turadi, shu sabab u har safar yangidan yoziladi.
set -euo pipefail
cd "$(dirname "$0")/.."
npm run build
url=$(git remote get-url origin); name=$(git config user.name); mail=$(git config user.email); rev=$(git rev-parse --short HEAD)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp -r dist/. "$tmp"; touch "$tmp/.nojekyll"
cd "$tmp"
git init -q -b gh-pages; git config user.name "$name"; git config user.email "$mail"; git config core.autocrlf false
git add -A; git commit -q -m "Yig'ma: $rev"
git push -q -f "$url" gh-pages
echo "gh-pages yangilandi ($rev)"
