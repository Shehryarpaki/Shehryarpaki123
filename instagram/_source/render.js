const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const only=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:1400},deviceScaleFactor:1});
for(const f of fs.readdirSync('.').filter(f=>/^p\d.*\.html$/.test(f)&&(!only||f.startsWith(only)))){const slug=f.replace('.html','');fs.mkdirSync('out/'+slug,{recursive:true});
 await p.goto('file://'+process.cwd()+'/'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const ss=await p.$$('section.s');for(let i=0;i<ss.length;i++)await ss[i].screenshot({path:`out/${slug}/${String(i+1).padStart(2,'0')}.jpg`,type:'jpeg',quality:92});
 console.log(slug,ss.length)}
await b.close()})();
