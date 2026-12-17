#!/usr/bin/env bash
# Rebuild template/Course-Template-TAMU.imscc from template/src and regenerate the preview.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -f template/Course-Template-TAMU.imscc
(cd template/src && zip -qXr ../Course-Template-TAMU.imscc imsmanifest.xml . -x '.*')
python3 tools/build_preview.py template/src preview/index.html
cp template/src/web_resources/course_image/*.png preview/course_image/
python3 tools/check_package.py template/Course-Template-TAMU.imscc
