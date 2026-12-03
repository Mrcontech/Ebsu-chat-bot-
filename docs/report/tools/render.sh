#!/bin/bash
# Renders figures/svg/*.svg to figures/*.png at 2x with headless Chrome.
cd "$(dirname "$0")/../figures"
for f in svg/*.svg; do
  n=$(basename "$f" .svg)
  read w h < <(python3 -c "import re,sys;s=open('$f').read();m=re.search(r'width=\"(\d+)\" height=\"(\d+)\"',s);print(m.group(1),m.group(2))")
  google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --window-size=$w,$h --screenshot="$PWD/$n.png" "file://$PWD/$f" >/dev/null 2>&1
done
