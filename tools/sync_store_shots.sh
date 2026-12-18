#!/usr/bin/env bash
# Mağaza görselleri (tek şablon) → site görselleri. Kaynak: <uygulama>/store/screenshots_pro/tr/phone/01..04.png
# Hedef: assets/apps/<slug>-1..4.webp (520 px genişlik). Kullanım: bash tools/sync_store_shots.sh [klasör...]
set -e
SITE="$(cd "$(dirname "$0")/.." && pwd)"; DEV="$SITE/../.."
slug(){ case $1 in next-akademi) echo nextacademy;; cita) echo calisthenicspath;; *) echo "${1//-/}";; esac; }
for app in ${@:-$(ls "$DEV")}; do
  src="$DEV/$app/store/screenshots_pro/tr/phone"; [ -d "$src" ] || src="$DEV/$app/store/screenshots_pro/en/phone"; [ -d "$src" ] || src="$DEV/$app/store/screenshots_pro/phone"
  [ -f "$src/01.png" ] || continue
  s=$(slug "$app"); [ -d "$SITE/apps/$s" ] || { echo "sayfa yok: $s"; continue; }
  for i in 1 2 3 4; do
    [ -f "$src/0$i.png" ] && ffmpeg -loglevel error -y -i "$src/0$i.png" -vf scale=520:-2 -c:v libwebp -quality 82 "$SITE/assets/apps/$s-$i.webp"
  done
  echo "ok $s"
done
