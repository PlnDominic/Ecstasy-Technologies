# scene37..40 (W53): Jokran Hotel, Thrive Edu, Amor De Dios, Solani Construction.
s10 = open('build_scenes10.py').read()
exec(s10[:s10.index("VID = {")])
T = dict(hook=0.2, phone=3.2, c1=3.9, c2=9.3, c3=13.4, end=17.4, dur=24.0)
VID = {
 37: dict(DIR='w53jk', BG='#FBF5EE', INK='#2A1710', ACC='#8A4B24', ACCTXT='#FFFFFF', MUTED='#8B7D72', FRAME='#1D1D1F', FRAME2='#D9C3B0',
   HOOK="Ranking 3 ways<br>to pick a room:<br><em>worst to best.</em>", CLIENT='Jokran Hotel', SC=[0,30,4480,835],
   CAPS=["#3: Show up and hope", "#2: Ask someone for photos", "#1: See room and price online"]),
 38: dict(DIR='w53th', BG='#0E1A0E', INK='#F4F7F1', ACC='#7ACB5A', ACCTXT='#0E1A0E', MUTED='#A6B3A2', FRAME='#000000', FRAME2='#2F4A26',
   HOOK="How to help people<br>find the right<br><em>programme fast.</em>", CLIENT='Thrive Edu', SC=[0,0,655,2060],
   CAPS=["Enquiry and Donate up top", "Four clear themes", "Shop items, bought on WhatsApp"]),
 39: dict(DIR='w53am', BG='#FFFFFF', INK='#111827', ACC='#B91C1C', ACCTXT='#FFFFFF', MUTED='#86868B', FRAME='#111827', FRAME2='#F1C4C4',
   HOOK="Why do people<br>still send company<br><em>profiles as PDFs?</em>", CLIENT='Amor De Dios', SC=[0,0,850,4850],
   CAPS=["What they do, right on top", "Who they are, with a site photo", "Work listed by type"]),
 40: dict(DIR='w53so', BG='#0D0D0F', INK='#F5F5F7', ACC='#FF7A1A', ACCTXT='#140A02', MUTED='#A1A1A8', FRAME='#000000', FRAME2='#5A3414',
   HOOK="POV: you are<br>about to pick<br><em>a contractor.</em>", CLIENT='Solani Construction', SC=[0,0,3405,4180],
   CAPS=["What they build, right on top", "A timeline of the projects", "The people behind the work"]),
}
for n, c in VID.items():
    c['T'] = T
    js = JS.replace('%(T)s', json.dumps(T)).replace('%(SC)s', json.dumps(c['SC'])).replace('%(CAPS)s', json.dumps(c['CAPS']))
    open(f'scene{n}.html', 'w').write(page(c['BG'], TEMPLATE_CSS % c, BODY % c, js, T['dur'], FL))
    print('built', n)
