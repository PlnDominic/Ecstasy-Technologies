#!/bin/bash
cd "$(dirname "$0")"
for n in 26 27 28 29; do
 ( node render.js v full scene$n > r$n.log 2>&1 && EV=events$n.json DUR=22.6 OUT=sfx_n$n.wav CFG=1 python3 synth.py > syn$n.log 2>&1 && echo ok > done$n.txt || echo fail > done$n.txt ) &
done
wait
