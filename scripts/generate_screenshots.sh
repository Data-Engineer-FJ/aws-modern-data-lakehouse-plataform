#!/bin/bash

set -e

mkdir -p docs/screenshots

echo "Generating screenshots..."

convert \
  -background "#1e1e1e" \
  -fill white \
  -font DejaVu-Sans-Mono \
  -pointsize 18 \
  label:"$(cat docs/evidence/terraform-validation.txt)" \
  docs/screenshots/01-terraform-validation.png

convert \
  -background "#1e1e1e" \
  -fill white \
  -font DejaVu-Sans-Mono \
  -pointsize 16 \
  label:"$(head -40 docs/evidence/pytest-results.txt)" \
  docs/screenshots/02-pytest-results.png

convert \
  -background "#1e1e1e" \
  -fill white \
  -font DejaVu-Sans-Mono \
  -pointsize 18 \
  label:"$(cat docs/evidence/data-quality.txt)" \
  docs/screenshots/03-data-quality.png

convert \
  -background "#1e1e1e" \
  -fill white \
  -font DejaVu-Sans-Mono \
  -pointsize 16 \
  label:"$(cat docs/evidence/gold-metrics.txt)" \
  docs/screenshots/04-gold-metrics.png

echo "Done."