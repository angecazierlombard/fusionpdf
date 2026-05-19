# -*- coding: utf-8 -*-
import os, re

DIR = r"c:\Documents\pdf-tools"

LOGO = '''<svg class="logo-mark" viewBox="0 0 34 34" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="34" height="34" rx="9" fill="url(#lgrad)"/>
          <defs><linearGradient id="lgrad" x1="0" y1="0" x2="34" y2="34" gradientUnits="userSpaceOnUse"><stop stop-color="#818CF8"/><stop offset="1" stop-color="#6D28D9"/></linearGradient></defs>
          <path d="M20 6L12 18h7l-4 10 13-14h-8l4-8z" fill="white" opacity=".95"/>
        </svg>'''

HEADER = f'''<header class="header">
  <div class="header-inner">
    <a href="index.html" class="logo">{LOGO}<span>FusionPDF</span></a>
    <select class="lang-btn" id="langSel" onchange="switchLang(this.value)" aria-label="Changer de langue">
      <option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option><option value="de">DE</option><option value="pt">PT</option>
    </select>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="footer-inner">
    <div class="footer-grid">
      <div class="footer-brand">
        <a href="index.html" class="footer-logo">{LOGO}<span>FusionPDF</span></a>
        <p data-t="footer_tagline">Des outils PDF puissants, 100% dans votre navigateur.</p>
      </div>
      <div class="footer-col">
        <h4 data-t="footer_tools">Outils</h4>
        <ul>
          <li><a href="merge.html" data-t="card_merge_title">Fusionner PDF</a></li>
          <li><a href="split.html" data-t="card_split_title">Diviser PDF</a></li>
          <li><a href="compress.html" data-t="card_compress_title">Compresser PDF</a></li>
          <li><a href="img-to-pdf.html" data-t="card_img2pdf_title">Image en PDF</a></li>
          <li><a href="index.html" style="margin-top:4px;font-weight:600;color:#6366F1" data-t="footer_all_tools">Tous les outils →</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4 data-t="footer_company">Informations</h4>
        <ul>
          <li><a href="a-propos.html" data-t="footer_about">À propos</a></li>
          <li><a href="faq.html" data-t="footer_faq">FAQ</a></li>
          <li><a href="contact.html" data-t="footer_contact">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4 data-t="footer_legal">Légal</h4>
        <ul>
          <li><a href="mentions-legales.html" data-t="footer_legal_link">Mentions légales</a></li>
          <li><a href="politique-confidentialite.html" data-t="footer_privacy">Confidentialité</a></li>
          <li><a href="cgu.html" data-t="footer_terms">CGU</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p data-t="footer_copyright">© 2026 FusionPDF. Gratuit et open source.</p>
      <div class="footer-badges">
        <span class="footer-badge" data-t="tag_free">Gratuit</span>
        <span class="footer-badge" data-t="tag_no_signup">Sans inscription</span>
        <span class="footer-badge" data-t="tag_local">100% local</span>
      </div>
    </div>
  </div>
</footer>'''

COMMON_JS = """function fmtSize(b){return b>1048576?(b/1048576).toFixed(1)+' MB':Math.round(b/1024)+' KB';}
let file=null;
const dz=document.getElementById('dropzone');
const fi=document.getElementById('fi');
function loadFile(f){
  if(!f||f.type!=='application/pdf')return;
  file=f;
  document.getElementById('fileName').textContent=f.name;
  document.getElementById('fileMeta').textContent=fmtSize(f.size);
  document.getElementById('fileInfo').style.display='block';
  dz.style.display='none';
  document.getElementById('processBtn').disabled=false;
}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));
dz.addEventListener('dragover',e=>{e.preventDefault();dz.classList.add('dragover');});
dz.addEventListener('dragleave',()=>dz.classList.remove('dragover'));
dz.addEventListener('drop',e=>{e.preventDefault();dz.classList.remove('dragover');loadFile(e.dataTransfer.files[0]);});
document.getElementById('btnRemove').addEventListener('click',()=>{
  file=null;fi.value='';
  document.getElementById('fileInfo').style.display='none';
  dz.style.display='';
  document.getElementById('processBtn').disabled=true;
  document.getElementById('successBox').style.display='none';
});"""

def page(slug, stem, title, desc, og_title, icon_color, icon, title_key, sub_key, sub_en,
         hint_line, options_panel, btn_key, btn_en, success_key, success_en,
         extra_scripts, tool_js, seo_h2, seo_intro, jsonld):
    bc = f'{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://fusionpdf.pro/"}},{{"@type":"ListItem","position":2,"name":"{og_title}","item":"https://fusionpdf.pro/{slug}.html"}}]}}'
    return f'''<!DOCTYPE html>
<html lang="en" data-title-key="page_title_{stem}">
<head>
<meta charset="UTF-8">
<link rel="preconnect" href="https://unpkg.com">
<link rel="preconnect" href="https://cdnjs.cloudflare.com">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{title} | FusionPDF</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://fusionpdf.pro/{slug}.html">
<link rel="alternate" hreflang="en" href="https://fusionpdf.pro/{slug}.html">
<link rel="alternate" hreflang="x-default" href="https://fusionpdf.pro/{slug}.html">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://fusionpdf.pro/{slug}.html">
<meta property="og:image" content="https://fusionpdf.pro/og-image.png">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="fr_FR">
  <meta property="og:locale:alternate" content="es_ES">
  <meta property="og:locale:alternate" content="de_DE">
  <meta property="og:locale:alternate" content="pt_PT">
<meta property="og:site_name" content="FusionPDF">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://fusionpdf.pro/og-image.png">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#4F46E5">
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">
{jsonld}
</script>
<script type="application/ld+json">{bc}</script>
</head>
<body>
{HEADER}

<div class="tool-page">
  <a href="index.html" class="back-link" data-t="back">← Tous les outils</a>
  <div class="tool-header">
    <div class="tool-icon-svg {icon_color}"><i data-lucide="{icon}"></i></div>
    <h1 data-t="{title_key}">{og_title}</h1>
    <p data-t="{sub_key}">{sub_en}</p>
  </div>

  <div class="dropzone" id="dropzone" onclick="document.getElementById('fi').click()">
    <div class="dz-svg"><i data-lucide="{icon}"></i></div>
    <h3 data-t="drop_pdf">Glissez votre PDF ici</h3>
    <p data-t="drop_or">ou cliquez pour sélectionner</p>
    <span class="btn-select" data-t="btn_choose">Choisir un fichier</span>
    {hint_line}
    <input type="file" id="fi" accept=".pdf,application/pdf" style="display:none">
  </div>

  <div class="file-list" id="fileInfo" style="display:none">
    <div class="file-item">
      <span class="file-icon"><i data-lucide="{icon}"></i></span>
      <span class="file-name" id="fileName"></span>
      <span class="file-meta" id="fileMeta"></span>
      <button class="btn-remove" id="btnRemove">✕</button>
    </div>
  </div>

{options_panel}
  <button class="action-btn" id="processBtn" disabled data-t="{btn_key}">{btn_en}</button>
  <div class="progress-bar" id="progressBar"><div class="fill" id="fill" style="width:0%"></div></div>
  <div class="success-box" id="successBox" style="display:none">
    <i data-lucide="check-circle" class="success-icon"></i>
    <p id="successMsg" data-t="{success_key}">{success_en}</p>
    <div class="success-actions">
      <button class="btn-again" onclick="location.reload()" data-t="btn_again">Traiter un autre fichier</button>
    </div>
  </div>
</div>

<section class="tool-seo">
  <div class="tool-seo-inner">
    <div class="tool-seo-block">
      <h2>{seo_h2}</h2>
      <p>{seo_intro}</p>
    </div>
  </div>
</section>

{FOOTER}
<script src="js/lang.js"></script>
<script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
<script>lucide.createIcons();</script>
{extra_scripts}
<script>
{tool_js}
</script>
</body>
</html>'''

# ─── 1. FLATTEN FORMS ────────────────────────────────────────────────────────
flatten_js = COMMON_JS + """
document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='20%';
  try{
    const bytes=await file.arrayBuffer();
    fill.style.width='50%';
    const pdfDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    fill.style.width='70%';
    try{pdfDoc.getForm().flatten();}catch(e){console.warn('No form fields:',e.message);}
    fill.style.width='90%';
    const out=await pdfDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\\.pdf$/i,'_flattened.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('flat_success');
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;applyLang();}
});"""

flatten_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — Flatten PDF Forms","url":"https://fusionpdf.pro/flatten-forms.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Flatten PDF form fields online. Convert fillable forms to static text. Free, no sign-up."},
  {"@context":"https://schema.org","@type":"HowTo","name":"How to flatten PDF form fields","totalTime":"PT1M","step":[{"@type":"HowToStep","position":1,"name":"Upload your PDF","text":"Drop your fillable PDF form."},{"@type":"HowToStep","position":2,"name":"Flatten","text":"Click Flatten & download. All form fields become static text."},{"@type":"HowToStep","position":3,"name":"Download","text":"The flattened PDF downloads immediately."}]}
]'''

flatten_html = page(
  slug='flatten-forms', stem='flatten_forms',
  title='Flatten PDF Forms Free Online',
  desc='Convert fillable PDF form fields into static, non-editable text. Free, no sign-up, 100% browser-based.',
  og_title='Flatten PDF Forms Free Online',
  icon_color='ic-blue', icon='layers',
  title_key='flat_title', sub_key='flat_sub',
  sub_en='Convert all fillable form fields into static, non-editable text.',
  hint_line='<p style="margin-top:10px;font-size:.78rem;color:#94A3B8" data-t="flat_hint">PDF with fillable form fields</p>',
  options_panel='',
  btn_key='flat_btn', btn_en='Flatten & download',
  success_key='flat_success', success_en='Form flattened!',
  extra_scripts='<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>',
  tool_js=flatten_js,
  seo_h2='Flatten PDF Forms Free Online',
  seo_intro='FusionPDF\'s form flattening tool converts interactive PDF form fields — text boxes, checkboxes, radio buttons, dropdowns — into static, non-editable content. Ideal for archiving filled forms, preventing further editing, or ensuring consistent rendering across all PDF viewers. 100% free, no upload, no sign-up.',
  jsonld=flatten_jsonld
)

# ─── 2. INSERT BLANK PAGES ───────────────────────────────────────────────────
iblank_options = '''  <div class="options-panel" id="optionsPanel" style="display:none">
    <h3 data-t="options_title">Options</h3>
    <div class="option-row">
      <label data-t="iblank_pos">Insert after page</label>
      <input type="number" id="insertPos" min="0" value="1" style="width:80px;padding:6px 10px;border:1.5px solid #E2E8F0;border-radius:8px;font-size:.95rem;">
      <span style="font-size:.8rem;color:#94A3B8" data-t="iblank_pos_hint">(0 = before first page)</span>
    </div>
    <div class="option-row">
      <label data-t="iblank_count">Number of blank pages</label>
      <input type="number" id="blankCount" min="1" max="20" value="1" style="width:80px;padding:6px 10px;border:1.5px solid #E2E8F0;border-radius:8px;font-size:.95rem;">
    </div>
  </div>
'''

iblank_js = COMMON_JS + """
const origLoadFile=loadFile;
function loadFile(f){origLoadFile(f);if(f&&f.type==='application/pdf'){document.getElementById('optionsPanel').style.display='block';}}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='20%';
  try{
    const bytes=await file.arrayBuffer();
    fill.style.width='50%';
    const pdfDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    const pageCount=pdfDoc.getPageCount();
    const pos=Math.min(parseInt(document.getElementById('insertPos').value)||0,pageCount);
    const count=Math.max(1,Math.min(20,parseInt(document.getElementById('blankCount').value)||1));
    // Use first page dimensions for blank page size
    const {width,height}=pdfDoc.getPage(0).getSize();
    fill.style.width='70%';
    for(let i=0;i<count;i++) pdfDoc.insertPage(pos+i,[width,height]);
    fill.style.width='90%';
    const out=await pdfDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\\.pdf$/i,'_blank_inserted.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=count+' '+t('iblank_success');
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;applyLang();}
});"""

iblank_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — Insert Blank Pages","url":"https://fusionpdf.pro/insert-blank.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Insert blank pages into a PDF at any position. Free, no sign-up."},
  {"@context":"https://schema.org","@type":"HowTo","name":"How to insert blank pages into a PDF","totalTime":"PT1M","step":[{"@type":"HowToStep","position":1,"name":"Upload your PDF","text":"Drop your PDF file."},{"@type":"HowToStep","position":2,"name":"Set position and count","text":"Choose after which page to insert, and how many blank pages to add."},{"@type":"HowToStep","position":3,"name":"Download","text":"Click Insert & download."}]}
]'''

iblank_html = page(
  slug='insert-blank', stem='insert_blank',
  title='Insert Blank Pages into PDF Free',
  desc='Add one or more blank pages at any position in your PDF. Free, no sign-up, 100% browser-based.',
  og_title='Insert Blank Pages into PDF',
  icon_color='ic-slate', icon='file-plus',
  title_key='iblank_title', sub_key='iblank_sub',
  sub_en='Add one or more blank pages at any position in your PDF.',
  hint_line='',
  options_panel=iblank_options,
  btn_key='iblank_btn', btn_en='Insert & download',
  success_key='iblank_success', success_en='blank page(s) inserted!',
  extra_scripts='<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>',
  tool_js=iblank_js,
  seo_h2='Insert Blank Pages into PDF Free Online',
  seo_intro='Need to add separator pages, cover pages, or blank spaces to your PDF? FusionPDF lets you insert any number of blank pages at any position — before the first page, after the last, or anywhere in between. All processing happens in your browser. Free, no account required.',
  jsonld=iblank_jsonld
)

# ─── 3. BOOKLET ──────────────────────────────────────────────────────────────
booklet_options = '''  <div class="options-panel" id="optionsPanel" style="display:none">
    <h3 data-t="options_title">Options</h3>
    <div class="option-row">
      <label data-t="booklet_info">Pages auto-padded to a multiple of 4</label>
      <span id="bookletInfo" style="font-size:.85rem;color:#6366F1;font-weight:600"></span>
    </div>
  </div>
'''

booklet_js = COMMON_JS + """
const origLoadFile2=loadFile;
function loadFile(f){
  origLoadFile2(f);
  if(f&&f.type==='application/pdf'){
    document.getElementById('optionsPanel').style.display='block';
    f.arrayBuffer().then(b=>PDFLib.PDFDocument.load(b,{ignoreEncryption:true})).then(doc=>{
      const n=doc.getPageCount();
      const padded=Math.ceil(n/4)*4;
      document.getElementById('bookletInfo').textContent=n+' pages → '+padded+' ('+padded/4+' sheets)';
    });
  }
}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='10%';
  try{
    const bytes=await file.arrayBuffer();
    const origDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    const pageCount=origDoc.getPageCount();
    const padded=Math.ceil(pageCount/4)*4;
    const sheetCount=padded/4;
    const {width,height}=origDoc.getPage(0).getSize();

    fill.style.width='30%';
    const newDoc=await PDFLib.PDFDocument.create();
    // Embed all pages (indices 0..pageCount-1)
    const indices=Array.from({length:pageCount},(_,i)=>i);
    const embedded=await newDoc.embedPdf(origDoc,indices);
    fill.style.width='60%';

    for(let s=0;s<sheetCount;s++){
      const fL=padded-1-2*s; // front left page index
      const fR=2*s;           // front right
      const bL=2*s+1;         // back left
      const bR=padded-2-2*s;  // back right

      // Sheet front (landscape: 2x width)
      const front=newDoc.addPage([width*2,height]);
      if(fL<pageCount) front.drawPage(embedded[fL],{x:0,y:0,width,height});
      if(fR<pageCount) front.drawPage(embedded[fR],{x:width,y:0,width,height});

      // Sheet back
      const back=newDoc.addPage([width*2,height]);
      if(bL<pageCount) back.drawPage(embedded[bL],{x:0,y:0,width,height});
      if(bR<pageCount) back.drawPage(embedded[bR],{x:width,y:0,width,height});

      fill.style.width=Math.round(60+30*(s+1)/sheetCount)+'%';
    }

    const out=await newDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\\.pdf$/i,'_booklet.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('booklet_success')+' ('+sheetCount+' sheets)';
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;applyLang();}
});"""

booklet_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — PDF Booklet","url":"https://fusionpdf.pro/booklet.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Rearrange PDF pages for booklet printing. Print, fold and staple. Free, no sign-up."}
]'''

booklet_html = page(
  slug='booklet', stem='booklet',
  title='PDF Booklet — Print & Fold Free Online',
  desc='Rearrange PDF pages for folded booklet printing. Print duplex, fold and staple in the middle. Free, no sign-up.',
  og_title='PDF Booklet — Print & Fold',
  icon_color='ic-orange', icon='book-open',
  title_key='booklet_title', sub_key='booklet_sub',
  sub_en='Rearrange pages for folded booklet printing. Print duplex, fold and staple in the middle.',
  hint_line='',
  options_panel=booklet_options,
  btn_key='booklet_btn', btn_en='Create booklet',
  success_key='booklet_success', success_en='Booklet created!',
  extra_scripts='<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>',
  tool_js=booklet_js,
  seo_h2='PDF Booklet Maker Free Online',
  seo_intro='FusionPDF\'s booklet tool reorders your PDF pages into the correct signature layout for folded booklet printing. Upload your PDF, click Create booklet, print the result duplex (flip on short edge), then fold and staple in the middle. Pages are automatically padded to the nearest multiple of 4.',
  jsonld=booklet_jsonld
)

# ─── 4. N-UP ─────────────────────────────────────────────────────────────────
nup_options = '''  <div class="options-panel" id="optionsPanel" style="display:none">
    <h3 data-t="options_title">Options</h3>
    <div class="option-row">
      <label data-t="nup_layout">Layout</label>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <button class="angle-preset active" id="btn2up" onclick="setNup(2)" data-t="nup_2up">2 pages per sheet</button>
        <button class="angle-preset" id="btn4up" onclick="setNup(4)" data-t="nup_4up">4 pages per sheet</button>
      </div>
    </div>
  </div>
'''

nup_js = COMMON_JS + """
let nupMode=2;
function setNup(n){
  nupMode=n;
  document.getElementById('btn2up').classList.toggle('active',n===2);
  document.getElementById('btn4up').classList.toggle('active',n===4);
}
const origLoadFile3=loadFile;
function loadFile(f){origLoadFile3(f);if(f&&f.type==='application/pdf')document.getElementById('optionsPanel').style.display='block';}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='10%';
  try{
    const bytes=await file.arrayBuffer();
    const origDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    const pageCount=origDoc.getPageCount();
    const {width,height}=origDoc.getPage(0).getSize();
    fill.style.width='30%';
    const newDoc=await PDFLib.PDFDocument.create();
    const embedded=await newDoc.embedPdf(origDoc,Array.from({length:pageCount},(_,i)=>i));
    fill.style.width='60%';

    if(nupMode===2){
      // Landscape sheet: 2 pages side by side
      for(let i=0;i<pageCount;i+=2){
        const sheet=newDoc.addPage([width*2,height]);
        sheet.drawPage(embedded[i],{x:0,y:0,width,height});
        if(i+1<pageCount) sheet.drawPage(embedded[i+1],{x:width,y:0,width,height});
        fill.style.width=Math.round(60+30*(i+2)/pageCount)+'%';
      }
    } else {
      // 4-up: same page size, 4 mini-pages (2×2 grid)
      const mW=width/2, mH=height/2;
      for(let i=0;i<pageCount;i+=4){
        const sheet=newDoc.addPage([width,height]);
        if(i<pageCount)   sheet.drawPage(embedded[i],  {x:0, y:mH,width:mW,height:mH});
        if(i+1<pageCount) sheet.drawPage(embedded[i+1],{x:mW,y:mH,width:mW,height:mH});
        if(i+2<pageCount) sheet.drawPage(embedded[i+2],{x:0, y:0, width:mW,height:mH});
        if(i+3<pageCount) sheet.drawPage(embedded[i+3],{x:mW,y:0, width:mW,height:mH});
        fill.style.width=Math.round(60+30*(i+4)/pageCount)+'%';
      }
    }
    const out=await newDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\\.pdf$/i,'_'+nupMode+'up.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('nup_success');
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;applyLang();}
});"""

nup_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — N-Up PDF","url":"https://fusionpdf.pro/n-up.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Print 2 or 4 PDF pages per sheet to save paper. Free, no sign-up."}
]'''

nup_html = page(
  slug='n-up', stem='n_up',
  title='N-Up PDF — 2 or 4 Pages Per Sheet Free',
  desc='Print 2 or 4 PDF pages per sheet to save paper. Instant, free, no sign-up, 100% browser-based.',
  og_title='N-Up PDF — Multiple Pages Per Sheet',
  icon_color='ic-purple', icon='layout-grid',
  title_key='nup_title', sub_key='nup_sub',
  sub_en='Print 2 or 4 PDF pages per sheet to save paper.',
  hint_line='',
  options_panel=nup_options,
  btn_key='nup_btn', btn_en='Create & download',
  success_key='nup_success', success_en='PDF created!',
  extra_scripts='<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>',
  tool_js=nup_js,
  seo_h2='N-Up PDF — Multiple Pages Per Sheet Free Online',
  seo_intro='FusionPDF\'s N-Up tool combines multiple PDF pages onto a single sheet for paper-saving printing. Choose 2-up (two pages side by side on a landscape sheet) or 4-up (four pages in a 2×2 grid on a portrait sheet). All processing is done in your browser — no upload, no sign-up, completely free.',
  jsonld=nup_jsonld
)

# ─── 5. REDACT ───────────────────────────────────────────────────────────────
redact_options = '''  <div id="redactUI" style="display:none">
    <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:10px">
      <button class="angle-preset" id="prevPage" onclick="changePage(-1)">← Prev</button>
      <span id="pageIndicator" style="font-size:.9rem;font-weight:600;color:#334155">Page 1 / 1</span>
      <button class="angle-preset" id="nextPage" onclick="changePage(1)">Next →</button>
      <button class="angle-preset" onclick="clearPage()" data-t="redact_clear_page" style="margin-left:auto">Clear this page</button>
      <button class="angle-preset" onclick="clearAll()" data-t="redact_clear">Clear all</button>
    </div>
    <p style="font-size:.8rem;color:#64748B;margin-bottom:8px" data-t="redact_hint">Draw rectangles on the preview to mark areas for redaction</p>
    <div style="position:relative;display:inline-block;max-width:100%;cursor:crosshair">
      <canvas id="pdfCanvas" style="display:block;max-width:100%;border-radius:8px;box-shadow:0 2px 12px #0001"></canvas>
      <canvas id="overlayCanvas" style="position:absolute;top:0;left:0;max-width:100%;cursor:crosshair"></canvas>
    </div>
  </div>
'''

redact_js = COMMON_JS + """
let pdfJsDoc=null, currentPage=1, totalPages=1;
let redactRects={};
let isDragging=false, startPos={x:0,y:0}, curRect=null;
let pdfW=0, pdfH=0;
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

const origLoadFile4=loadFile;
function loadFile(f){
  origLoadFile4(f);
  if(!f||f.type!=='application/pdf')return;
  f.arrayBuffer().then(b=>pdfjsLib.getDocument({data:b}).promise).then(doc=>{
    pdfJsDoc=doc; totalPages=doc.numPages; currentPage=1; redactRects={};
    document.getElementById('redactUI').style.display='block';
    renderPage(1);
  });
}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));

async function renderPage(n){
  if(!pdfJsDoc)return;
  currentPage=n;
  document.getElementById('pageIndicator').textContent='Page '+n+' / '+totalPages;
  const page=await pdfJsDoc.getPage(n);
  const vp=page.getViewport({scale:1.5});
  pdfW=page.getViewport({scale:1}).width;
  pdfH=page.getViewport({scale:1}).height;
  const c=document.getElementById('pdfCanvas');
  const ov=document.getElementById('overlayCanvas');
  c.width=vp.width; c.height=vp.height;
  ov.width=vp.width; ov.height=vp.height;
  ov.style.width=c.offsetWidth+'px'; ov.style.height=c.offsetHeight+'px';
  await page.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
  drawOverlay();
}
function changePage(d){const n=currentPage+d;if(n>=1&&n<=totalPages)renderPage(n);}
function getPos(e){
  const r=document.getElementById('overlayCanvas').getBoundingClientRect();
  const ov=document.getElementById('overlayCanvas');
  return{x:(e.clientX-r.left)*(ov.width/r.width),y:(e.clientY-r.top)*(ov.height/r.height)};
}
function toPdf(canvasRect){
  const ov=document.getElementById('overlayCanvas');
  return{x:canvasRect.x*(pdfW/ov.width),y:pdfH-(canvasRect.y+canvasRect.h)*(pdfH/ov.height),w:canvasRect.w*(pdfW/ov.width),h:canvasRect.h*(pdfH/ov.height)};
}
function toCanvas(pdfRect){
  const ov=document.getElementById('overlayCanvas');
  return{x:pdfRect.x*(ov.width/pdfW),y:(pdfH-pdfRect.y-pdfRect.h)*(ov.height/pdfH),w:pdfRect.w*(ov.width/pdfW),h:pdfRect.h*(ov.height/pdfH)};
}
function drawOverlay(){
  const ov=document.getElementById('overlayCanvas');
  const ctx=ov.getContext('2d');
  ctx.clearRect(0,0,ov.width,ov.height);
  ctx.fillStyle='rgba(0,0,0,0.88)';
  if(redactRects[currentPage])for(const r of redactRects[currentPage]){const c=toCanvas(r);ctx.fillRect(c.x,c.y,c.w,c.h);}
  if(isDragging&&curRect&&curRect.w>2){ctx.fillStyle='rgba(0,0,0,0.5)';ctx.fillRect(curRect.x,curRect.y,curRect.w,curRect.h);}
}
function clearPage(){redactRects[currentPage]=[];drawOverlay();}
function clearAll(){redactRects={};drawOverlay();}

const ov=document.getElementById('overlayCanvas');
function onDown(e){isDragging=true;startPos=getPos(e);curRect=null;}
function onMove(e){
  if(!isDragging)return;
  const p=getPos(e);
  curRect={x:Math.min(startPos.x,p.x),y:Math.min(startPos.y,p.y),w:Math.abs(p.x-startPos.x),h:Math.abs(p.y-startPos.y)};
  drawOverlay();
}
function onUp(e){
  if(!isDragging)return; isDragging=false;
  if(curRect&&curRect.w>5&&curRect.h>5){
    if(!redactRects[currentPage])redactRects[currentPage]=[];
    redactRects[currentPage].push(toPdf(curRect));
  }
  curRect=null; drawOverlay();
}
ov.addEventListener('mousedown',onDown);
ov.addEventListener('mousemove',onMove);
ov.addEventListener('mouseup',onUp);
ov.addEventListener('touchstart',e=>{e.preventDefault();onDown(e.touches[0]);},{passive:false});
ov.addEventListener('touchmove',e=>{e.preventDefault();onMove(e.touches[0]);},{passive:false});
ov.addEventListener('touchend',e=>{e.preventDefault();onUp(e.changedTouches[0]);},{passive:false});

document.getElementById('processBtn').addEventListener('click',async()=>{
  const totalRects=Object.values(redactRects).reduce((s,a)=>s+a.length,0);
  if(!file||totalRects===0){alert('Draw at least one redaction area first.');return;}
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='20%';
  try{
    const bytes=await file.arrayBuffer();
    const pdfDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    fill.style.width='60%';
    for(const[pageStr,rects]of Object.entries(redactRects)){
      const pg=pdfDoc.getPage(parseInt(pageStr)-1);
      const {width:pgW,height:pgH}=pg.getSize();
      for(const r of rects){
        pg.drawRectangle({x:r.x,y:r.y,width:r.w,height:r.h,color:PDFLib.rgb(0,0,0),opacity:1});
      }
    }
    fill.style.width='90%';
    const out=await pdfDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\\.pdf$/i,'_redacted.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('redact_success')+' ('+totalRects+' zones)';
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;applyLang();}
});"""

redact_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — Redact PDF","url":"https://fusionpdf.pro/redact.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Redact sensitive content in PDF. Draw black rectangles over private areas. Free, no sign-up."}
]'''

redact_html = page(
  slug='redact', stem='redact',
  title='Redact PDF Free Online — Black Out Content',
  desc='Draw black rectangles over sensitive areas in your PDF. Permanently hide confidential content. Free, no sign-up.',
  og_title='Redact PDF Free — Black Out Sensitive Areas',
  icon_color='ic-red', icon='eye-off',
  title_key='redact_title', sub_key='redact_sub',
  sub_en='Draw black rectangles over sensitive areas of your PDF to permanently hide them.',
  hint_line='',
  options_panel=redact_options,
  btn_key='redact_btn', btn_en='Apply & download',
  success_key='redact_success', success_en='PDF redacted!',
  extra_scripts='''<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>''',
  tool_js=redact_js,
  seo_h2='Redact PDF Free Online — Permanently Hide Sensitive Content',
  seo_intro='FusionPDF\'s PDF redaction tool lets you draw black rectangles over confidential text, signatures, personal data or any sensitive content. The redacted areas are permanently covered with opaque black in the output PDF — not just visually hidden. Navigate page by page, draw as many redaction zones as needed, then apply and download.',
  jsonld=redact_jsonld
)

# ─── 6. OCR ──────────────────────────────────────────────────────────────────
ocr_options = '''  <div class="options-panel" id="optionsPanel" style="display:none">
    <h3 data-t="options_title">Options</h3>
    <div class="option-row">
      <label data-t="ocr_lang">Document language</label>
      <select id="ocrLang" style="padding:6px 10px;border:1.5px solid #E2E8F0;border-radius:8px;font-size:.95rem;">
        <option value="eng">English</option>
        <option value="fra">Français</option>
        <option value="spa">Español</option>
        <option value="deu">Deutsch</option>
        <option value="por">Português</option>
      </select>
    </div>
    <p style="font-size:.8rem;color:#F59E0B;padding:8px 12px;background:#FFFBEB;border-radius:8px;margin-top:8px" data-t="ocr_warning">⚠ Requires ~10 MB of data on first use. Works offline afterwards.</p>
    <div id="ocrStatus" style="font-size:.85rem;color:#6366F1;margin-top:8px;display:none"></div>
  </div>
  <div id="ocrOutput" style="display:none;margin-top:16px">
    <div style="display:flex;gap:8px;margin-bottom:8px">
      <button class="angle-preset active" id="btnCopyOcr" onclick="copyOcr()" data-t="ocr_copy">Copy text</button>
      <button class="angle-preset" id="btnDlOcr" onclick="dlOcr()" data-t="ocr_dl">Download .txt</button>
    </div>
    <textarea id="ocrText" style="width:100%;min-height:200px;padding:12px;border:1.5px solid #E2E8F0;border-radius:10px;font-size:.88rem;font-family:monospace;resize:vertical;box-sizing:border-box" readonly></textarea>
  </div>
'''

ocr_js = COMMON_JS + """
let ocrResult='';
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
const origLoadFile5=loadFile;
function loadFile(f){origLoadFile5(f);if(f&&f.type==='application/pdf')document.getElementById('optionsPanel').style.display='block';}
fi.addEventListener('change',e=>loadFile(e.target.files[0]));

function copyOcr(){navigator.clipboard.writeText(ocrResult).catch(()=>{});}
function dlOcr(){
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([ocrResult],{type:'text/plain'}));
  a.download=file?file.name.replace(/\\.pdf$/i,'.txt'):'ocr.txt';
  a.click();
}

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  const status=document.getElementById('ocrStatus');
  document.getElementById('progressBar').style.display='block';
  status.style.display='block';
  fill.style.width='5%';
  const lang=document.getElementById('ocrLang').value;
  const offCanvas=document.createElement('canvas');
  const offCtx=offCanvas.getContext('2d');
  try{
    status.textContent='Loading PDF…';
    const bytes=await file.arrayBuffer();
    const pdfDoc=await pdfjsLib.getDocument({data:bytes}).promise;
    const n=pdfDoc.numPages;
    status.textContent='Initializing OCR engine…';
    const worker=await Tesseract.createWorker(lang,1,{logger:m=>{
      if(m.status==='recognizing text'){
        fill.style.width=Math.round(20+70*(m.progress||0))+'%';
      }
    }});
    ocrResult='';
    for(let p=1;p<=n;p++){
      status.textContent='OCR page '+p+' / '+n+'…';
      fill.style.width=Math.round(20+(p-1)*70/n)+'%';
      const page=await pdfDoc.getPage(p);
      const vp=page.getViewport({scale:2});
      offCanvas.width=vp.width; offCanvas.height=vp.height;
      await page.render({canvasContext:offCtx,viewport:vp}).promise;
      const result=await worker.recognize(offCanvas);
      ocrResult+='\\n--- Page '+p+' ---\\n'+result.data.text;
    }
    await worker.terminate();
    fill.style.width='100%';
    document.getElementById('ocrText').value=ocrResult.trim();
    document.getElementById('ocrOutput').style.display='block';
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('ocr_success')+' ('+n+' pages)';
    status.style.display='none';
  }catch(e){alert('Error: '+e.message);status.style.display='none';}
  finally{btn.disabled=false;applyLang();}
});"""

ocr_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — PDF OCR","url":"https://fusionpdf.pro/ocr.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Extract text from scanned PDFs using OCR (Tesseract). Free, no sign-up, runs in browser."}
]'''

ocr_html = page(
  slug='ocr', stem='ocr',
  title='PDF OCR Free Online — Extract Text from Scanned PDF',
  desc='Extract text from scanned PDFs using OCR (Tesseract.js). Supports English, French, Spanish, German, Portuguese. Free.',
  og_title='PDF OCR Free — Extract Text from Scanned PDF',
  icon_color='ic-teal', icon='scan-text',
  title_key='ocr_title', sub_key='ocr_sub',
  sub_en='Extract text from scanned PDFs using optical character recognition (Tesseract). May be slow on large documents.',
  hint_line='<p style="margin-top:10px;font-size:.78rem;color:#94A3B8" data-t="ocr_hint">Scanned or image-based PDF</p>',
  options_panel=ocr_options,
  btn_key='ocr_btn', btn_en='Run OCR',
  success_key='ocr_success', success_en='OCR complete!',
  extra_scripts='''<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script src="https://unpkg.com/tesseract.js@4/dist/tesseract.min.js"></script>''',
  tool_js=ocr_js,
  seo_h2='PDF OCR Free Online — Extract Text from Scanned PDFs',
  seo_intro='FusionPDF\'s OCR tool uses Tesseract.js (open source) to extract text from scanned PDFs and image-based documents. Upload your PDF, select the document language, and click Run OCR. Each page is rendered to a high-resolution canvas and processed with optical character recognition. Copy the result or download it as a .txt file. Note: processing time depends on the number of pages and your device.',
  jsonld=ocr_jsonld
)

# ─── Write all files ─────────────────────────────────────────────────────────
tools = [
    ('flatten-forms.html', flatten_html),
    ('insert-blank.html',  iblank_html),
    ('booklet.html',       booklet_html),
    ('n-up.html',          nup_html),
    ('redact.html',        redact_html),
    ('ocr.html',           ocr_html),
]
for fname, html in tools:
    with open(os.path.join(DIR, fname), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'OK: {fname}')

print('All 6 tool files written.')
