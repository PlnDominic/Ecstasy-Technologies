# scene30..33 (W51): Kings Towers, Becca's Luxe, Brainy Kings & Queens, Royalhome. Template from build_scenes8.
src = open('build_scenes2.py').read()
exec(src[:src.index("# ---------------- scene11")])
import json

TEMPLATE_CSS = """
#tag { font-family:'Jakarta'; font-weight:700; font-size:28px; letter-spacing:.36em; color:%(ACC)s; white-space:nowrap; }
#hook { font-family:'Jakarta'; font-weight:800; font-size:104px; line-height:1.0; letter-spacing:-.04em; color:%(INK)s; white-space:nowrap; }
#hook em { font-style:normal; color:%(ACC)s; }
#phone { width:580px; height:1180px; border-radius:76px; background:#fff; overflow:hidden; box-shadow:0 0 0 10px %(FRAME)s, 0 0 0 12px %(FRAME2)s; }
#phone img { position:absolute; left:0; top:62px; width:580px; }
#isl { width:160px; height:46px; border-radius:23px; background:%(FRAME)s; left:210px; top:22px; }
#cap { background:%(ACC)s; color:%(ACCTXT)s; border-radius:999px; font-family:'Jakarta'; font-weight:800; font-size:56px; letter-spacing:-.02em; padding:26px 58px; white-space:nowrap; }
#eB { font-family:'Jakarta'; font-weight:700; font-size:30px; letter-spacing:.34em; color:%(ACC)s; white-space:nowrap; }
#eH { font-family:'Jakarta'; font-weight:800; font-size:128px; line-height:1.0; letter-spacing:-.045em; color:%(INK)s; white-space:nowrap; text-align:center; }
#eH em { font-style:normal; color:%(ACC)s; }
#eC { font-family:'Jakarta'; font-weight:600; font-size:50px; color:%(INK)s; white-space:nowrap; }
#eW { background:%(ACC)s; color:%(ACCTXT)s; border-radius:999px; font-family:'Jakarta'; font-weight:800; font-size:50px; padding:28px 54px; white-space:nowrap; }
#eU { font-family:'Jakarta'; font-weight:500; font-size:36px; color:%(MUTED)s; white-space:nowrap; }
#eLogo { width:520px; background:#FFFFFF; border-radius:24px; padding:16px; }
"""
BODY = """<div class="abs" id="tag">ECSTASY TECHNOLOGIES</div>
<div class="abs" id="hook">%(HOOK)s</div>
<div class="abs" id="phone"><img id="pimg" src="assets/%(DIR)s/long.jpg"><div class="abs" id="isl"></div></div>
<div class="abs" id="cap">x</div>
<img class="abs" id="eLogo" src="assets/logo.png">
<div class="abs" id="eB">WEBSITE BUILT BY</div><div class="abs" id="eH">Ecstasy<br>Technologies<em>.</em></div>
<div class="abs" id="eC">for %(CLIENT)s</div>
<div class="abs" id="eW">WhatsApp +233 54 285 5399</div><div class="abs" id="eU">www.ecstasytechnologies.com</div>
"""
JS = """
function prep() { fit($('hook'), 940); fit($('eH'), 940); fit($('eC'), 940); fit($('eW'), 940); fit($('eU'), 940); }
const T = %(T)s;
const K = 580 / 390;
const SC = %(SC)s;
const CAPS = %(CAPS)s.map((c, i) => [c, [T.c1, T.c2, T.c3][i], [T.c2, T.c3, T.end - 0.2][i]]);
const EVENTS = [{ t: 0.2, k: 'swell' }, { t: 0.5, k: 'pluck' }, { t: T.phone - 0.1, k: 'whoosh' }, { t: T.phone + 0.2, k: 'slam' },
  { t: T.c1 + 0.5, k: 'whoosh' }, { t: T.c1, k: 'pluck' }, { t: T.c2, k: 'chime' }, { t: T.c2 + 0.6, k: 'click' }, { t: T.c3 - 0.4, k: 'whoosh' }, { t: T.c3, k: 'pluck' },
  { t: T.end - 0.1, k: 'whoosh' }, { t: T.end + 0.3, k: 'chord' }, { t: T.end + 1.6, k: 'tick' }, { t: T.end + 3.0, k: 'tick' }];
function cx(el) { return (W - el.offsetWidth) / 2; }
function scrollAt(t) {
  const e = (a, b, p, q) => lerp(p, q, easeInOut((t - a) / (b - a)));
  const a1 = T.c1 + 0.5, a2 = T.c2 - 0.3, a3 = T.c3 - 0.4;
  if (t < a1) return SC[0];
  if (t < a1 + 1.7) return e(a1, a1 + 1.7, SC[0], SC[1]);
  if (t < a2) return SC[1];
  if (t < a2 + 1.6) return e(a2, a2 + 1.6, SC[1], SC[2]);
  if (t < a3) return SC[2];
  if (t < a3 + 1.4) return e(a3, a3 + 1.4, SC[2], SC[3]);
  return SC[3];
}
function seek(t) {
  reveal($('tag'), t, T.hook, T.end, 90, 120, 0.8);
  reveal($('hook'), t, T.hook + 0.2, T.phone, 90, 560, 1.0);
  {
    const pk = EXPO((t - T.phone) / 1.2), out = easeInOut((t - T.end + 0.5) / 0.5), S = scrollAt(t);
    $('phone').style.transform = `translate(250px,${540 + (1 - pk) * 140 + out * 1300}px) perspective(2000px) rotateY(${(1 - pk) * -36}deg) rotateX(${(1 - pk) * 10}deg) scale(${lerp(0.86, 1, pk)})`;
    $('phone').style.transformOrigin = '50% 50%'; $('phone').style.opacity = vis(t, T.phone, T.end + 0.6) ? clamp((t - T.phone) / .25) : 0;
    $('pimg').style.transform = `translateY(${-S * K}px)`;
  }
  CAPS.forEach(([txt, a, b], i) => { const el = $('cap'); if (t >= a - 0.01 && t < b) { el.textContent = txt; fit(el, 940); reveal(el, t, a, b, (W - el.offsetWidth) / 2, 1770, 0.7); } });
  if (t < CAPS[0][1] || t >= CAPS[2][2]) $('cap').style.opacity = 0;
  const E = T.end;
  reveal($('eLogo'), t, E, 99, cx($('eLogo')), 230, 0.9);
  reveal($('eB'), t, E + 0.3, 99, cx($('eB')), 600, 0.8); reveal($('eH'), t, E + 0.5, 99, cx($('eH')), 670, 1.0);
  reveal($('eC'), t, E + 1.2, 99, cx($('eC')), 1010, 0.8);
  reveal($('eW'), t, E + 1.8, 99, cx($('eW')), 1180, 0.8); reveal($('eU'), t, E + 2.1, 99, cx($('eU')), 1310, 0.8);
}
"""
FL = "'800 40px Jakarta', '700 40px Jakarta', '600 40px Jakarta', '500 40px Jakarta'"
VID = {
 30: dict(DIR='w51kt', BG='#FFF8F6', INK='#1D1D1F', ACC='#D7261E', ACCTXT='#FFFFFF', MUTED='#86868B', FRAME='#1D1D1F', FRAME2='#E5C9C6',
   HOOK="POV: a guest<br>wants a room<br><em>tonight.</em>", CLIENT='Kings Towers Hotel',
   T=dict(hook=0.2, phone=3.2, c1=3.9, c2=9.3, c3=13.4, end=17.4, dur=24.0), SC=[0,650,1330,1948],
   CAPS=["Book Your Stay, right on top", "A price on every room", "Photos, phone and Book Now"]),
 31: dict(DIR='w51bl', BG='#2A2230', INK='#F7F2F5', ACC='#E7A4BE', ACCTXT='#2A2230', MUTED='#B9AAB3', FRAME='#000000', FRAME2='#6B4A5A',
   HOOK="Why do people<br>still order souvenirs<br><em>in DMs?</em>", CLIENT="Becca's Luxe",
   T=dict(hook=0.2, phone=3.2, c1=3.9, c2=9.3, c3=13.4, end=17.4, dur=24.0), SC=[0,1700,3290,6020],
   CAPS=["Every souvenir, with its price", "A package for every occasion", "Order Now, or a custom order"]),
 32: dict(DIR='w51bk', BG='#FBF5EC', INK='#2B0F0F', ACC='#B3231C', ACCTXT='#FFFFFF', MUTED='#7A6A60', FRAME='#2B0F0F', FRAME2='#D9C3B0',
   HOOK="Nobody tells you<br>what a school site<br><em>must show.</em>", CLIENT='Brainy Kings &amp; Queens Montessori',
   T=dict(hook=0.2, phone=3.2, c1=3.9, c2=9.3, c3=13.4, end=17.4, dur=24.0), SC=[0,1780,3620,4640],
   CAPS=["Every stage, from age 2.5", "Why families choose you", "Admissions open: Apply Now"]),
 33: dict(DIR='w51rh', BG='#0B0F19', INK='#F4F4F5', ACC='#C9A86A', ACCTXT='#14100A', MUTED='#A8AAB3', FRAME='#000000', FRAME2='#5A4A2A',
   HOOK="If you run a hotel,<br>know this:<br><em>guests look first.</em>", CLIENT='Royalhome Comfort Hotel',
   T=dict(hook=0.2, phone=3.2, c1=3.9, c2=9.3, c3=13.4, end=17.4, dur=24.0), SC=[0,2450,3650,5770],
   CAPS=["Real rooms, price per night", "A full photo gallery", "Phone and location, easy to find"]),
}
for n, c in VID.items():
    css = TEMPLATE_CSS % c
    body = BODY % c
    js = JS.replace('%(T)s', json.dumps(c['T'])).replace('%(SC)s', json.dumps(c['SC'])).replace('%(CAPS)s', json.dumps(c['CAPS']))
    open(f'scene{n}.html', 'w').write(page(c['BG'], css, body, js, c['T']['dur'], FL))
    print('built', n)
