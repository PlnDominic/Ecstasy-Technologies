#!/bin/bash
# W53: render scene37..40 frames + SFX, and two grooves.
cd "$(dirname "$0")"
(STYLE=afro DUR=24 OUT=afro24.wav python3 groove.py > g53a.log 2>&1) &
(STYLE=lofi DUR=24 OUT=lofi24.wav python3 groove.py > g53b.log 2>&1) &
for n in 37 38 39 40; do
 ( node render.js v full scene$n > /dev/null 2>&1 && EV=events$n.json DUR=24.0 OUT=sfx_n$n.wav CFG=1 python3 synth.py > syn$n.log 2>&1 && echo ok > done$n.txt || echo fail > done$n.txt ) &
done
wait
