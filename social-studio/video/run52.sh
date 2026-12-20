#!/bin/bash
# W52: render scene34..36 frames + SFX, and two grooves.
cd "$(dirname "$0")"
(STYLE=afro DUR=24 OUT=afro24.wav python3 groove.py > g52a.log 2>&1) &
(STYLE=lofi DUR=24 OUT=lofi24.wav python3 groove.py > g52b.log 2>&1) &
for n in 34 35 36; do
 ( node render.js v full scene$n > r$n.log 2>&1 && EV=events$n.json DUR=24.0 OUT=sfx_n$n.wav CFG=1 python3 synth.py > syn$n.log 2>&1 && echo ok > done$n.txt || echo fail > done$n.txt ) &
done
wait
