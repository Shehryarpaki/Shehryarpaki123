import json
caps=[('Your customers','price their own order.'),('The chart and total','update as they tap.'),('A receipt','prints itself.'),('One slide.','The order lands on WhatsApp.')]
css="""@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=JetBrains+Mono:wght@500;700&display=block');
*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
.f{width:1080px;height:1920px;position:relative;background:#15120f;color:#f1ebe1;font-family:'Bricolage Grotesque';overflow:hidden}
.cap{position:absolute;top:110px;left:80px;right:80px}
.cap h1{font-weight:800;font-size:84px;line-height:.95;letter-spacing:-.04em}.cap h1 span{color:#ff5a1f}
.ph{position:absolute;left:190px;top:350px;width:700px;height:1515px;border-radius:70px;background:#0b0a09;box-shadow:0 0 0 3px #2a2724,0 50px 120px -30px #000}
.k{position:absolute;bottom:40px;left:80px;right:80px;display:flex;justify-content:space-between;font:500 26px 'JetBrains Mono';opacity:.6}
.end{position:absolute;inset:0;background:#ff5a1f;color:#15120f;padding:300px 100px}
.end h1{font-weight:800;font-size:150px;line-height:.9;letter-spacing:-.05em}
.end p{font-size:48px;margin-top:60px;font-weight:500;max-width:18ch;line-height:1.2}
.cta{display:inline-flex;gap:20px;align-items:center;margin-top:90px;background:#15120f;color:#f1ebe1;border-radius:999px;padding:30px 50px;font-weight:700;font-size:52px}
.cta span{font:700 40px 'JetBrains Mono';background:#ff5a1f;color:#15120f;padding:8px 20px;border-radius:14px}
"""
fr=''.join(f'<div class="f"><div class="cap"><h1>{a}<br><span>{b}</span></h1></div><div class="ph"></div><div class="k"><span>@yourwebsite.pk</span><span>Concept · not affiliated</span></div></div>' for a,b in caps)
fr+='<div class="f"><div class="end"><h1>Want this on your website?</h1><p>Free concept first. Rs 50,000 only if you want it live.</p><div class="cta">DM us <span>SITE</span></div></div><div class="k" style="color:#15120f"><span>@yourwebsite.pk</span><span>Lahore</span></div></div>'
open('reelbg.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{fr}')
