# W53 voiceovers (Piper, en_GB jenny). Brand name in {} is spoken slower.
import wave, re, json, os
from piper import PiperVoice, SynthesisConfig
LINES = [
 ('j1','Ranking three ways to pick a room.'),
 ('j2','Number three. Show up and hope there is a room.'),
 ('j3','Number two. Ask someone for photos.'),
 ('j4','Number one. See the price online.'),
 ('j5','Jokran Hotel, built by {Ecstasy Technologies}.'),
 ('t1','How do you help people find the right programme?'),
 ('t2','On Thrive Edu, enquiry and donate are up top.'),
 ('t3','Then four clear themes.'),
 ('t4','And shop items, on WhatsApp.'),
 ('t5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('a1','Why do people still send profiles as P D Fs?'),
 ('a2','Amor De Dios says what they do, right on top.'),
 ('a3','Then who they are.'),
 ('a4','And work, listed by type.'),
 ('a5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('c1','P O V. You are about to pick a contractor.'),
 ('c2','Solani Construction shows what they build, right on top.'),
 ('c3','A timeline of projects.'),
 ('c4','And the people behind it.'),
 ('c5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
]
MODEL = os.environ['PIPER_MODEL']; BASE, BRAND = 1.10, 1.14
v = PiperVoice.load(MODEL)
def seg(text, scale, path):
    with wave.open(path, 'wb') as w: v.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=scale))
    with wave.open(path) as w: return w.getparams(), w.readframes(w.getnframes())
os.makedirs('vo', exist_ok=True)
out = json.load(open('vo/durations.json')) if os.path.exists('vo/durations.json') else {}
for key, text in LINES:
    parts = [p for p in re.split(r'(\{[^}]+\})', text) if re.search(r'\w', p)]
    frames = b''; params = None
    for p in parts:
        isb = p.startswith('{'); t = p.strip('{} ')
        params, fr = seg(t.strip(), BRAND if isb else BASE, 'vo/_tmp.wav')
        sil = bytes(int(params.framerate * 0.14) * params.sampwidth)
        frames += (sil if isb and frames else b'') + fr + (sil if isb else b'')
    with wave.open(f'vo/{key}.wav', 'wb') as w:
        w.setparams(params); w.writeframes(frames)
    out[key] = round(len(frames) / params.sampwidth / params.framerate, 2); print(key, out[key])
json.dump(out, open('vo/durations.json', 'w'))
