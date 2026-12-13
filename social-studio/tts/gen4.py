# W51 voiceovers (Piper, en_GB jenny). Brand name in {} is spoken slower.
import wave, re, json, os
from piper import PiperVoice, SynthesisConfig
LINES = [
 ('k1','POV: a guest wants a room tonight.'),
 ('k2','On Kings Towers Hotel, they pick dates and check availability, right on top.'),
 ('k3','Every room shows its price.'),
 ('k4','Then photos, phone numbers, and Book Now.'),
 ('k5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('b1','Why do people still order souvenirs in DMs?'),
 ('b2',"On Becca's Luxe, every souvenir shows its price."),
 ('b3','There is a package for every occasion.'),
 ('b4','Then customers tap Order Now, or book a custom order.'),
 ('b5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('r1','Nobody tells you what a school website must show.'),
 ('r2','Brainy Kings and Queens shows every stage, from age two and a half.'),
 ('r3','Then why families choose them, with real campus photos.'),
 ('r4','And Apply Now, one tap away.'),
 ('r5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
 ('h1','If you run a hotel, know this. Guests look first.'),
 ('h2','Royalhome shows real rooms, with the price per night.'),
 ('h3','A full photo gallery, inside and out.'),
 ('h4','And the phone number and location, easy to find.'),
 ('h5','Built by {Ecstasy Technologies}. Message us on WhatsApp.'),
]
MODEL = os.environ['PIPER_MODEL']; BASE, BRAND = 1.10, 1.14
v = PiperVoice.load(MODEL)
def seg(text, scale, path):
    with wave.open(path, 'wb') as w: v.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=scale))
    with wave.open(path) as w: return w.getparams(), w.readframes(w.getnframes())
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
