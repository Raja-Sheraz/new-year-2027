#!/bin/sh
# our board next to the designer's export: exports/cmp-d.png, exports/cmp-m.png
cd "$(dirname "$0")/../exports"
ffmpeg -loglevel error -y -i board-d.png -i desktop-4x.png -filter_complex "[0]scale=-2:1500[a];[1]scale=-2:1500[b];[a][b]hstack" -frames:v 1 cmp-d.png &
ffmpeg -loglevel error -y -i board-m.png -i mobile-4x.png -filter_complex "[0]scale=600:-2,pad=620:2100:0:0:gray[a];[1]scale=600:-2,pad=620:2100:0:0:gray[b];[a][b]hstack" -frames:v 1 cmp-m.png & wait
