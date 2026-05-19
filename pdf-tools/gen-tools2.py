# -*- coding: utf-8 -*-
import os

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
          <li><a href="index.html" style="margin-top:4px;font-weight:600;color:#6366F1" data-t="footer_all_tools">Tous les outils &rarr;</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4 data-t="footer_company">Informations</h4>
        <ul>
          <li><a href="a-propos.html" data-t="footer_about">&Agrave; propos</a></li>
          <li><a href="faq.html" data-t="footer_faq">FAQ</a></li>
          <li><a href="contact.html" data-t="footer_contact">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4 data-t="footer_legal">L&eacute;gal</h4>
        <ul>
          <li><a href="mentions-legales.html" data-t="footer_legal_link">Mentions l&eacute;gales</a></li>
          <li><a href="politique-confidentialite.html" data-t="footer_privacy">Confidentialit&eacute;</a></li>
          <li><a href="cgu.html" data-t="footer_terms">CGU</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p data-t="footer_copyright">&copy; 2026 FusionPDF. Gratuit et open source.</p>
      <div class="footer-badges">
        <span class="footer-badge" data-t="tag_free">Gratuit</span>
        <span class="footer-badge" data-t="tag_no_signup">Sans inscription</span>
        <span class="footer-badge" data-t="tag_local">100% local</span>
      </div>
    </div>
  </div>
</footer>'''

PDFJS_SRC = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js'
PDFJS_WORKER = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js'
PDFLIB_SRC = 'https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js'
LUCIDE_SRC = 'https://unpkg.com/lucide@latest/dist/umd/lucide.min.js'
JSZIP_SRC = 'https://unpkg.com/jszip@3.10.1/dist/jszip.min.js'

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
         extra_scripts, tool_js, seo_h2, seo_intro, jsonld, extra_body=''):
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
  <a href="index.html" class="back-link" data-t="back">&#8592; Tous les outils</a>
  <div class="tool-header">
    <div class="tool-icon-svg {icon_color}"><i data-lucide="{icon}"></i></div>
    <h1 data-t="{title_key}">{og_title}</h1>
    <p data-t="{sub_key}">{sub_en}</p>
  </div>

  <div class="dropzone" id="dropzone" onclick="document.getElementById('fi').click()">
    <div class="dz-svg"><i data-lucide="{icon}"></i></div>
    <h3 data-t="drop_pdf">Glissez votre PDF ici</h3>
    <p data-t="drop_or">ou cliquez pour s&eacute;lectionner</p>
    <span class="btn-select" data-t="btn_choose">Choisir un fichier</span>
    {hint_line}
    <input type="file" id="fi" accept=".pdf,application/pdf" style="display:none">
  </div>

  <div class="file-list" id="fileInfo" style="display:none">
    <div class="file-item">
      <span class="file-icon"><i data-lucide="{icon}"></i></span>
      <span class="file-name" id="fileName"></span>
      <span class="file-meta" id="fileMeta"></span>
      <button class="btn-remove" id="btnRemove">&#x2715;</button>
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
{extra_body}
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
<script src="{LUCIDE_SRC}"></script>
<script>lucide.createIcons();</script>
{extra_scripts}
<script>
{COMMON_JS}
{tool_js}
</script>
</body>
</html>'''

# ─────────────────────────────────────────────────────────────────────────────
# 1. PDF THUMBNAILS
# ─────────────────────────────────────────────────────────────────────────────
thumb_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — PDF Thumbnails","url":"https://fusionpdf.pro/thumbnails.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Generate thumbnail previews of all PDF pages. Download as PNG. Free, no sign-up."},
  {"@context":"https://schema.org","@type":"HowTo","name":"How to generate PDF thumbnails","totalTime":"PT1M","step":[{"@type":"HowToStep","position":1,"name":"Upload PDF","text":"Drop your PDF file."},{"@type":"HowToStep","position":2,"name":"Preview","text":"All pages render as thumbnails automatically."},{"@type":"HowToStep","position":3,"name":"Download","text":"Click a thumbnail to save as PNG, or download all as ZIP."}]}
]'''

thumb_js = r"""
const pdfjsLib=window['pdfjs-dist/build/pdf'];
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
let thumbCanvases=[];

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  const pb=document.getElementById('progressBar');
  pb.style.display='block';
  fill.style.width='5%';
  thumbCanvases=[];
  const grid=document.getElementById('thumbGrid');
  grid.innerHTML='';
  grid.style.display='grid';
  try{
    const bytes=await file.arrayBuffer();
    const pdf=await pdfjsLib.getDocument({data:bytes}).promise;
    const n=pdf.numPages;
    for(let p=1;p<=n;p++){
      fill.style.width=Math.round(5+90*(p/n))+'%';
      const pg=await pdf.getPage(p);
      const vp=pg.getViewport({scale:0.5});
      const c=document.createElement('canvas');
      c.width=vp.width; c.height=vp.height;
      await pg.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
      thumbCanvases.push(c);
      const wrap=document.createElement('div');
      wrap.style.cssText='text-align:center;cursor:pointer;';
      wrap.title='Click to download page '+p+' as PNG';
      c.style.cssText='border:1px solid #E2E8F0;border-radius:6px;max-width:100%;box-shadow:0 1px 4px rgba(0,0,0,.08);';
      const label=document.createElement('p');
      label.style.cssText='margin:4px 0 0;font-size:.72rem;color:#64748B;';
      label.textContent='Page '+p;
      const idx=p-1;
      wrap.addEventListener('click',()=>dlPage(idx,p));
      wrap.appendChild(c);
      wrap.appendChild(label);
      grid.appendChild(wrap);
    }
    fill.style.width='100%';
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=n+' pages';
    document.getElementById('dlAllBtn').style.display='inline-block';
    applyLang();
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;}
});

function dlPage(idx,pageNum){
  const c=thumbCanvases[idx];
  const a=document.createElement('a');
  a.href=c.toDataURL('image/png');
  a.download='page-'+pageNum+'.png';
  a.click();
}

document.getElementById('dlAllBtn').addEventListener('click',async()=>{
  if(!thumbCanvases.length)return;
  const zip=new JSZip();
  thumbCanvases.forEach((c,i)=>{
    const b64=c.toDataURL('image/png').split(',')[1];
    zip.file('page-'+(i+1)+'.png',b64,{base64:true});
  });
  const blob=await zip.generateAsync({type:'blob'});
  const a=document.createElement('a');
  a.href=URL.createObjectURL(blob);
  a.download=(file?file.name.replace(/\.pdf$/i,''):'pdf')+'_thumbnails.zip';
  a.click();
});
"""

thumb_extra_body = '''  <div id="thumbGrid" style="display:none;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px;margin:16px 0;"></div>
  <button id="dlAllBtn" class="action-btn" style="display:none;margin-top:8px;" data-t="thumb_dl_all">Download all as ZIP</button>'''

thumb_html = page(
    slug='thumbnails', stem='thumbnails',
    title='PDF Thumbnails — Preview All Pages Free Online',
    desc='Instantly preview all pages of your PDF as thumbnails. Click to download as PNG or get all pages as a ZIP. Free, no upload, no sign-up.',
    og_title='PDF Thumbnails — Preview All Pages',
    icon_color='ic-indigo', icon='image',
    title_key='thumb_title', sub_key='thumb_sub',
    sub_en='Preview every page of your PDF as a thumbnail. Click any page to download as PNG.',
    hint_line='<p style="margin-top:10px;font-size:.78rem;color:#94A3B8" data-t="thumb_hint">PDF only</p>',
    options_panel='',
    btn_key='thumb_btn', btn_en='Generate Thumbnails',
    success_key='thumb_success', success_en='Thumbnails generated!',
    extra_scripts=f'<script src="{PDFJS_SRC}"></script><script src="{JSZIP_SRC}"></script>',
    tool_js=thumb_js,
    seo_h2='PDF Thumbnails — Visualize Every Page Instantly',
    seo_intro='FusionPDF\'s thumbnail tool renders every page of your PDF as a small preview image directly in your browser. No upload, no server — everything stays on your device. Click any thumbnail to download it as a PNG, or grab all pages at once as a ZIP archive. Perfect for quickly checking page content, creating visual indexes, or extracting specific pages as images.',
    jsonld=thumb_jsonld,
    extra_body=thumb_extra_body,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. CROP WHITE MARGINS
# ─────────────────────────────────────────────────────────────────────────────
cropw_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — Crop White Margins PDF","url":"https://fusionpdf.pro/crop-margins.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Auto-detect and remove white margins from PDF pages. Free, browser-based, no upload."},
  {"@context":"https://schema.org","@type":"HowTo","name":"How to crop white margins from a PDF","totalTime":"PT1M","step":[{"@type":"HowToStep","position":1,"name":"Upload PDF","text":"Drop your PDF — scanned documents work great."},{"@type":"HowToStep","position":2,"name":"Crop","text":"Click Crop margins. White borders are auto-detected and removed."},{"@type":"HowToStep","position":3,"name":"Download","text":"The cropped PDF downloads immediately."}]}
]'''

cropw_js = r"""
const pdfjsLib=window['pdfjs-dist/build/pdf'];
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

function detectBounds(canvas,threshold,padding){
  const ctx=canvas.getContext('2d');
  const w=canvas.width,h=canvas.height;
  const d=ctx.getImageData(0,0,w,h).data;
  let minX=w,maxX=0,minY=h,maxY=0;
  for(let y=0;y<h;y++){
    for(let x=0;x<w;x++){
      const i=(y*w+x)*4;
      if(d[i]<threshold||d[i+1]<threshold||d[i+2]<threshold){
        if(x<minX)minX=x; if(x>maxX)maxX=x;
        if(y<minY)minY=y; if(y>maxY)maxY=y;
      }
    }
  }
  if(maxX===0)return null;
  return{
    x:Math.max(0,minX-padding),y:Math.max(0,minY-padding),
    x2:Math.min(w,maxX+padding),y2:Math.min(h,maxY+padding)
  };
}

document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='5%';
  const threshold=parseInt(document.getElementById('thresholdSel').value);
  const padding=parseInt(document.getElementById('paddingSel').value);
  try{
    const bytes=await file.arrayBuffer();
    // Step 1: detect bounds with PDF.js
    const pdfjsDoc=await pdfjsLib.getDocument({data:bytes.slice(0)}).promise;
    const n=pdfjsDoc.numPages;
    const boundsArr=[];
    for(let p=1;p<=n;p++){
      fill.style.width=Math.round(5+40*(p/n))+'%';
      const pg=await pdfjsDoc.getPage(p);
      const vp=pg.getViewport({scale:1.5});
      const c=document.createElement('canvas');
      c.width=vp.width; c.height=vp.height;
      await pg.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
      boundsArr.push({vp,b:detectBounds(c,threshold,padding)});
    }
    fill.style.width='50%';
    // Step 2: apply crop with pdf-lib
    const pdfDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    const pages=pdfDoc.getPages();
    let cropped=0;
    for(let i=0;i<pages.length;i++){
      const pg=pages[i];
      const {vp,b}=boundsArr[i];
      if(!b){continue;}
      const pdfW=pg.getWidth(), pdfH=pg.getHeight();
      const sx=pdfW/vp.width, sy=pdfH/vp.height;
      // PDF coords: origin bottom-left
      const llx=b.x*sx;
      const lly=pdfH-(b.y2)*sy;
      const urx=b.x2*sx;
      const ury=pdfH-(b.y)*sy;
      pg.setMediaBox(llx,lly,urx-llx,ury-lly);
      cropped++;
    }
    fill.style.width='95%';
    const out=await pdfDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\.pdf$/i,'_cropped.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=cropped+' pages cropped';
    applyLang();
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;}
});
"""

cropw_options = '''  <div class="options-panel" style="margin:16px 0;">
    <div class="option-row">
      <label data-t="cropw_threshold">Sensitivity</label>
      <select id="thresholdSel" class="sel">
        <option value="250" data-t="cropw_thresh_high">High (removes near-white)</option>
        <option value="230" selected data-t="cropw_thresh_med">Medium (recommended)</option>
        <option value="200" data-t="cropw_thresh_low">Low (only pure white)</option>
      </select>
    </div>
    <div class="option-row">
      <label data-t="cropw_padding">Margin padding</label>
      <select id="paddingSel" class="sel">
        <option value="0">0 px</option>
        <option value="5" selected>5 px</option>
        <option value="10">10 px</option>
        <option value="20">20 px</option>
      </select>
    </div>
  </div>
'''

cropw_html = page(
    slug='crop-margins', stem='crop_margins',
    title='Crop White Margins from PDF Free Online',
    desc='Automatically detect and remove white margins from every page of your PDF. Perfect for scanned documents. Free, browser-based, no upload.',
    og_title='Crop White Margins from PDF',
    icon_color='ic-teal', icon='scan',
    title_key='cropw_title', sub_key='cropw_sub',
    sub_en='Auto-detect and remove white borders from every page. Great for scanned PDFs.',
    hint_line='<p style="margin-top:10px;font-size:.78rem;color:#94A3B8" data-t="cropw_hint">Works best on scanned documents</p>',
    options_panel=cropw_options,
    btn_key='cropw_btn', btn_en='Crop Margins & Download',
    success_key='cropw_success', success_en='Margins cropped!',
    extra_scripts=f'<script src="{PDFJS_SRC}"></script><script src="{PDFLIB_SRC}"></script>',
    tool_js=cropw_js,
    seo_h2='Crop White Margins from PDF — Auto-Detect & Remove',
    seo_intro='FusionPDF\'s margin cropping tool automatically analyzes each page of your PDF, detects the content area by finding non-white pixels, and removes the surrounding white space. Ideal for scanned documents with large borders, academic papers with excessive margins, or any PDF where you want to maximize content area. Adjust sensitivity and padding to get the perfect crop. 100% free, no upload.',
    jsonld=cropw_jsonld,
)

# ─────────────────────────────────────────────────────────────────────────────
# 3. REMOVE ANNOTATIONS
# ─────────────────────────────────────────────────────────────────────────────
rmannot_jsonld = '''[
  {"@context":"https://schema.org","@type":"WebApplication","name":"FusionPDF — Remove PDF Annotations","url":"https://fusionpdf.pro/remove-annotations.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Remove all comments, highlights, stamps and annotations from a PDF. Free, browser-based, no upload."},
  {"@context":"https://schema.org","@type":"HowTo","name":"How to remove annotations from a PDF","totalTime":"PT30S","step":[{"@type":"HowToStep","position":1,"name":"Upload PDF","text":"Drop your annotated PDF."},{"@type":"HowToStep","position":2,"name":"Remove","text":"Click Remove Annotations. All comments, highlights and stamps are deleted."},{"@type":"HowToStep","position":3,"name":"Download","text":"The clean PDF downloads immediately."}]}
]'''

rmannot_js = r"""
document.getElementById('processBtn').addEventListener('click',async()=>{
  if(!file)return;
  const btn=document.getElementById('processBtn');
  btn.disabled=true;
  const fill=document.getElementById('fill');
  document.getElementById('progressBar').style.display='block';
  fill.style.width='20%';
  try{
    const bytes=await file.arrayBuffer();
    fill.style.width='40%';
    const pdfDoc=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});
    fill.style.width='60%';
    let count=0;
    for(const pg of pdfDoc.getPages()){
      const annots=pg.node.lookup(PDFLib.PDFName.of('Annots'));
      if(annots){
        pg.node.delete(PDFLib.PDFName.of('Annots'));
        count++;
      }
    }
    fill.style.width='85%';
    const out=await pdfDoc.save();
    fill.style.width='100%';
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([out],{type:'application/pdf'}));
    a.download=file.name.replace(/\.pdf$/i,'_clean.pdf');
    a.click();
    document.getElementById('successBox').style.display='block';
    document.getElementById('successMsg').textContent=t('rmannot_success');
    applyLang();
  }catch(e){alert('Error: '+e.message);}
  finally{btn.disabled=false;}
});
"""

rmannot_html = page(
    slug='remove-annotations', stem='remove_annots',
    title='Remove PDF Annotations Free Online — Delete Comments & Highlights',
    desc='Permanently remove all comments, highlights, stamps, and annotations from a PDF. Free, browser-based, no upload, no sign-up.',
    og_title='Remove PDF Annotations',
    icon_color='ic-red', icon='message-square-x',
    title_key='rmannot_title', sub_key='rmannot_sub',
    sub_en='Delete all comments, highlights, stamps and annotations permanently.',
    hint_line='<p style="margin-top:10px;font-size:.78rem;color:#94A3B8" data-t="rmannot_hint">Removes all annotation types: comments, highlights, stamps, links</p>',
    options_panel='',
    btn_key='rmannot_btn', btn_en='Remove Annotations & Download',
    success_key='rmannot_success', success_en='Annotations removed!',
    extra_scripts=f'<script src="{PDFLIB_SRC}"></script>',
    tool_js=rmannot_js,
    seo_h2='Remove All Annotations from PDF — Comments, Highlights & More',
    seo_intro='FusionPDF\'s annotation remover deletes every annotation from your PDF in one click: text comments, sticky notes, highlights, underlines, strikethroughs, stamps, and drawing annotations. Ideal for sharing clean documents, removing reviewer feedback, or preparing a final version. The original text and images are untouched. 100% free, processed locally in your browser.',
    jsonld=rmannot_jsonld,
)

# ─────────────────────────────────────────────────────────────────────────────
# Write files
# ─────────────────────────────────────────────────────────────────────────────
files = {
    'thumbnails.html': thumb_html,
    'crop-margins.html': cropw_html,
    'remove-annotations.html': rmannot_html,
}

for fn, html in files.items():
    path = os.path.join(DIR, fn)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'OK: {fn}')

print('All 3 tool files written.')
