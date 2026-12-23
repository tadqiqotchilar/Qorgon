#!/bin/bash
# barcha askar varaqlari (tayyorlari o'tkazib yuboriladi): 3 oqim
L=(); for t in 1 2 3 4; do for u in sipoh kamon dehqon nayza pahlavon otliq tabib arava; do for m in blue red; do L+=("$u:$m:$t"); done; done; done; L+=(ayol:blue:1 erkak:blue:1 oqsoqol:blue:1)
for k in 0 1 2; do P=(); for i in "${!L[@]}"; do ((i%3==k)) && P+=("${L[$i]}"); done; TMO=1800 LINES_MAX=999 ./r.sh units psk "${P[@]}" > out/batch_$k.log & done; wait
ls out/u/*.png | wc -l; grep -h "FAIL\|Error" out/batch_[012].log
