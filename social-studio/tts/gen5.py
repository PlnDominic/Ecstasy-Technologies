# W52 voiceovers (Piper, en_GB jenny). Brand name in {} is spoken slower.
import wave, re, json, os
from piper import PiperVoice, SynthesisConfig
LINES = [
 ('m1','Why do people still book spa visits in DMs?'),
 ('m2','On Michelle Mayers Skincare and Spa, Start Your Journey is right on top.'),
 ('m3','The signature package shows its price.'),
 ('m4','And every treatment has Book Now.'),
 ('m5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('p1','If you run a salon, know this. Clients look first.'),
 ('p2','Persis Luxury Beauty World puts Book Appointment right on top.'),
 ('p3','Hair, makeup and nails, all listed.'),
 ('p4','Then real work, in a gallery.'),
 ('p5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('s1','How do you get customers to order without messaging you?'),
 ('s2','On Septer M, shoppers browse by category.'),
 ('s3','Every product shows its price, with Quick add.'),
 ('s4','Then delivery to the UK and Ghana, and secure checkout.'),
 ('s5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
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
