#!/usr/bin/env python3
"""Builds follow-ups/FOLLOW-UPS.html: one page with every brand's live website preview,
the WhatsApp message already typed (50k / 70k), and Open WhatsApp / Copy buttons.
Re-run after changing any site or message:  python3 follow-ups/build-dashboard.py"""
import re, os, json, gzip, base64, hashlib, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
md = open(os.path.join(ROOT, 'FOLLOW-UPS.md'), encoding='utf8').read()

SECTIONS = [['5', 'Batch 6: first message'], ['6', 'Batch 7: call first'], ['7', 'Batch 8: emailed Dec 23'], ['8', 'Batch 9: emailed Dec 26'], ['1', 'Follow up now'], ['2', 'First pitch'], ['4', 'New (emailed Dec 10)'], ['3', 'Instagram / visit']]
brands, sec = [], None
for line in md.split('\n'):
    m = re.match(r'## (\d)\.', line)
    if m: sec = m.group(1); continue
    m = re.match(r'\| (\d+) \| ([^|]+) \| ([^|]+) \|', line)
    if not (m and sec): continue
    no, name, third = m.group(1), m.group(2).strip(), m.group(3).strip()
    folder = next(iter(glob.glob(os.path.join(ROOT, f'{int(no):02d}-*'))), None)
    if not folder: continue
    slug = os.path.basename(folder).split('-', 1)[1]
    wa = re.search(r'wa\.me/(\d+)', line)
    rd = lambda f: open(os.path.join(folder, f), encoding='utf8').read().strip() if os.path.exists(os.path.join(folder, f)) else ''
    site = os.path.join(REPO, 'client-pitches', slug, 'index.html')
    brands.append(dict(no=int(no), name=name, sec=sec, slug=slug, folder=os.path.basename(folder),
                       phone=third if wa else '', how='' if wa else third, wa=wa.group(1) if wa else '',
                       m50=rd('message.txt'), m70=rd('message-70k.txt'),
                       site=open(site, encoding='utf8').read() if os.path.exists(site) else ''))

# De-duplicate the big shared <script>/<style> blocks (GSAP, Lenis, motion kit, liquid hero) across sites
blocks, order = {}, []
def dedupe(h):
    def rep(m):
        b = m.group(0)
        if len(b) < 4000: return b
        k = hashlib.sha1(b.encode()).hexdigest()[:10]
        if k not in blocks: blocks[k] = b; order.append(k)
        return f'\u0001{k}\u0001'
    return re.sub(r'<(script|style)\b[^>]*>.*?</\1>', rep, h, flags=re.S)
from PIL import Image
import io
def photo(folder):
    f = os.path.join(ROOT, folder, '1-send-this-photo.jpg')
    if not os.path.exists(f): return ''
    im = Image.open(f).convert('RGB'); im.thumbnail((1200, 1200))
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=72, optimize=True); return base64.b64encode(bio.getvalue()).decode()
for b in brands: b['site'] = dedupe(b['site']); b['photo'] = photo(b['folder'])
payload = json.dumps({'blocks': blocks, 'sites': {str(b['no']): b['site'] for b in brands}, 'photos': {str(b['no']): b['photo'] for b in brands}}, separators=(',', ':'))
blob = base64.b64encode(gzip.compress(payload.encode('utf8'), 9)).decode()
meta = [{k: v for k, v in b.items() if k not in ('site', 'photo')} for b in brands]

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Follow-ups · Shehryar</title><meta name="robots" content="noindex">
<style>
:root{--bg:#f4f1ea;--ink:#16140f;--mute:#6b665c;--line:#d9d3c6;--card:#fff;--wa:#128c4a;--acc:#1f3a2e}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}
header{background:var(--ink);color:#fff;padding:12px 16px 0}
header h1{font-size:17px;margin:0 0 2px;letter-spacing:-.01em}header p{margin:0 0 10px;color:#bdb7aa;font-size:12.5px}
.tabs{position:sticky;top:0;z-index:5;background:var(--ink);display:flex;gap:6px;overflow-x:auto;padding:8px 16px 10px;scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;border:1px solid #4a463d;background:none;color:#e9e4d8;border-radius:999px;padding:7px 12px;font:600 13px system-ui;cursor:pointer}
.tab[aria-pressed=true]{background:#fff;color:var(--ink);border-color:#fff}.tab b{opacity:.55;font-weight:600;margin-left:4px}
main{max-width:1100px;margin:0 auto;padding:14px 12px 60px;display:grid;gap:16px}
@media(min-width:900px){main{grid-template-columns:1fr 1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.top{display:flex;align-items:baseline;gap:10px;padding:14px 14px 8px}.no{font:700 12px ui-monospace,monospace;color:var(--mute)}
.top h2{font-size:17px;margin:0;flex:1}.ph{font:600 13px ui-monospace,monospace;color:var(--acc);white-space:nowrap}
.how{padding:0 14px 8px;color:var(--mute);font-size:13px}
.prev{position:relative;margin:0 14px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#111;height:480px}
.prev iframe{position:absolute;left:0;top:0;width:390px;height:844px;border:0;transform-origin:0 0;background:#fff}
.prev .ph-load{position:absolute;inset:0;display:grid;place-items:center;color:#aaa;font-size:13px}
.ctrl{display:flex;gap:8px;align-items:center;padding:10px 14px 0;flex-wrap:wrap}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden}
.seg button{border:0;background:none;padding:6px 12px;font:600 12.5px system-ui;cursor:pointer;color:var(--mute)}
.seg button[aria-pressed=true]{background:var(--ink);color:#fff}
.full{margin-left:auto;font:600 12.5px system-ui;color:var(--acc);background:none;border:0;cursor:pointer;text-decoration:underline}
textarea{display:block;width:calc(100% - 28px);margin:10px 14px 0;min-height:150px;border:1px solid var(--line);border-radius:10px;padding:10px;font:14px/1.45 system-ui;resize:vertical;background:#fbfaf7}
.btns{display:flex;gap:8px;padding:10px 14px 6px}
.btn{flex:1;display:inline-flex;justify-content:center;align-items:center;gap:6px;border-radius:10px;padding:12px;font:700 14px system-ui;text-decoration:none;border:0;cursor:pointer}
.go{background:var(--wa);color:#fff}.cp{background:#ece7dc;color:var(--ink)}
.btns.sm .btn{padding:9px;font-size:12.5px;font-weight:600}.sh{background:#1f3a2e;color:#fff}.dl,.dp{background:#ece7dc;color:var(--ink)}
.att{padding:0 14px 14px;color:var(--mute);font-size:12.5px}
.att code{background:#f1ede4;padding:1px 5px;border-radius:5px}
.toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:10px 16px;border-radius:999px;font-size:13px;opacity:0;transition:opacity .2s;pointer-events:none}
.toast.on{opacity:1}
.full-ov{position:fixed;inset:0;z-index:20;background:#000;display:none}.full-ov.on{display:block}
.full-ov iframe{width:100%;height:100%;border:0;background:#fff}
.full-ov button{position:absolute;top:10px;right:10px;z-index:2;border:0;border-radius:999px;padding:9px 14px;font:700 13px system-ui;background:#fff;cursor:pointer}
</style></head><body>
<header><h1>Follow-ups</h1><p>Pick 50k or 70k. <b>1. Open WhatsApp</b> opens the brand's chat with the message typed: send it. Then come back and tap <b>2. Send website file + photo</b>, choose WhatsApp and the same chat. If buttons don't work inside the Claude app, open this file in Chrome or Safari.</p>
</header><nav class="tabs" id="tabs"></nav>
<main id="list"><p>Loading…</p></main>
<div class="full-ov" id="ov"><button id="ovx">Close ✕</button><iframe id="ovf" sandbox="allow-scripts allow-popups allow-forms" title="Website full screen"></iframe></div>
<div class="toast" id="toast">Copied</div>
<script>
const META=__META__, SECS=__SECS__, B64="__BLOB__";
let SITES=null, BLOCKS=null, PHOTOS=null;
async function unpack(){
  const bin=Uint8Array.from(atob(B64),c=>c.charCodeAt(0));
  const ds=new Blob([bin]).stream().pipeThrough(new DecompressionStream('gzip'));
  const j=JSON.parse(await new Response(ds).text()); SITES=j.sites; BLOCKS=j.blocks; PHOTOS=j.photos;
}
const site=no=>(SITES[no]||'').replace(/\u0001(\w+)\u0001/g,(_,k)=>BLOCKS[k]||'');
const $=s=>document.querySelector(s), esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function toast(t){const e=$('#toast');e.textContent=t;e.classList.add('on');setTimeout(()=>e.classList.remove('on'),1400)}
function render(sec){
  const L=$('#list'); L.innerHTML='';
  META.filter(b=>b.sec===sec).forEach(b=>{
    const c=document.createElement('article'); c.className='card'; c.dataset.no=b.no;
    c.innerHTML=`<div class="top"><span class="no">#${b.no}</span><h2>${esc(b.name)}</h2>${b.phone?`<span class="ph">${esc(b.phone)}</span>`:''}</div>
      ${b.how?`<div class="how">${esc(b.how)} (no WhatsApp number: copy the message and send it as an Instagram DM)</div>`:''}
      <div class="prev"><div class="ph-load">Website loads when you scroll here…</div></div>
      <div class="ctrl"><span class="seg"><button aria-pressed="true" data-p="50">50k</button><button aria-pressed="false" data-p="70">70k</button></span><button class="full">Open website full screen</button></div>
      <textarea aria-label="Message">${esc(b.m50)}</textarea>
      <div class="btns">${b.wa?`<a class="btn go" target="_blank" rel="noopener">1. Open WhatsApp</a>`:''}<button class="btn sh">${b.wa?'2. ':''}Send website file + photo</button></div>
      <div class="btns sm"><button class="btn cp">Copy message</button><button class="btn dl">Save website file</button><button class="btn dp">Save photo</button></div>
      ${b.sec!=='3'?`<div class="att">Video (optional): <code>follow-ups/${b.folder}/2-send-this-video.mp4</code></div>`:''}`;
    const ta=c.querySelector('textarea'), go=c.querySelector('.go');
    const upd=()=>{if(go)go.href=`https://wa.me/${b.wa}?text=${encodeURIComponent(ta.value)}`};
    ta.addEventListener('input',upd); upd();
    c.querySelectorAll('.seg button').forEach(x=>x.onclick=()=>{c.querySelectorAll('.seg button').forEach(y=>y.setAttribute('aria-pressed',y===x));ta.value=x.dataset.p==='70'?b.m70:b.m50;upd()});
    const file=()=>new File([site(b.no)],`${b.slug}-website.html`,{type:'text/html'});
    const pic=()=>PHOTOS[b.no]?new File([Uint8Array.from(atob(PHOTOS[b.no]),x=>x.charCodeAt(0))],`${b.slug}-website.jpg`,{type:'image/jpeg'}):null;
    const save=f=>{const u=URL.createObjectURL(f),a=document.createElement('a');a.href=u;a.download=f.name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000);toast('Saved '+f.name)};
    c.querySelector('.dl').onclick=()=>save(file());
    c.querySelector('.dp').onclick=()=>{const p=pic();p?save(p):toast('No photo for this brand')};
    c.querySelector('.sh').onclick=async()=>{
      const f=file(), p=pic(); const tries=[p?[f,p]:[f],[f]];
      if(navigator.share&&navigator.canShare){for(const files of tries){if(navigator.canShare({files})){
        try{await navigator.share({files,title:b.name+' website',text:'Here is the website I made for '+b.name+'. Open the file to try it on your phone.'});return}catch(e){if(e.name==='AbortError')return}}}}
      save(f); toast('Sharing not available here: file saved. Attach it in WhatsApp as a Document.');
    };
    c.querySelector('.cp').onclick=async()=>{try{await navigator.clipboard.writeText(ta.value)}catch(e){ta.select();document.execCommand('copy')}toast('Message copied')};
    c.querySelector('.full').onclick=()=>{$('#ovf').srcdoc=site(b.no);$('#ov').classList.add('on')};
    L.appendChild(c); io.observe(c.querySelector('.prev'));
  });
  scrollTo(0,0);
}
// Load a live preview only while its card is on screen (keeps old phones smooth)
const io=new IntersectionObserver(es=>es.forEach(e=>{
  const p=e.target, no=p.closest('.card').dataset.no;
  if(e.isIntersecting&&!p.querySelector('iframe')){
    const f=document.createElement('iframe'); f.title='Website preview'; f.loading='lazy';
    f.setAttribute('sandbox','allow-scripts allow-popups allow-forms');
    const s=p.clientWidth/390; f.style.transform=`scale(${s})`; f.style.height=(p.clientHeight/s)+'px';
    f.srcdoc=site(no); p.appendChild(f);
  } else if(!e.isIntersecting){const f=p.querySelector('iframe'); if(f) f.remove();}
}),{rootMargin:'150px 0px'});
$('#ovx').onclick=()=>{$('#ov').classList.remove('on');$('#ovf').srcdoc=''};
(async()=>{
  await unpack();
  const T=$('#tabs'); let first=null;
  SECS.forEach(([k,label])=>{const n=META.filter(b=>b.sec===k).length; if(!n)return;
    const t=document.createElement('button'); t.className='tab'; t.innerHTML=`${label}<b>${n}</b>`;
    t.onclick=()=>{T.querySelectorAll('.tab').forEach(x=>x.setAttribute('aria-pressed',x===t));render(k)};
    T.appendChild(t); if(!first)first=t;});
  first.click();
})();
</script></body></html>'''
out = PAGE.replace('__META__', json.dumps(meta).replace('</','<\\/')).replace('__SECS__', json.dumps(SECTIONS)).replace('__BLOB__', blob)
open(os.path.join(ROOT, 'FOLLOW-UPS.html'), 'w', encoding='utf8').write(out)
print(f'{len(brands)} brands, {len(blocks)} shared blocks, FOLLOW-UPS.html {len(out)//1024} KB')
