# -*- coding: utf-8 -*-
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
DIR = r"c:\Documents\pdf-tools"

# ─────────────────────────────────────────────────────────────────────────────
# 1. Fix lang.js — add all missing keys
# ─────────────────────────────────────────────────────────────────────────────
with open(os.path.join(DIR, 'js', 'lang.js'), 'r', encoding='utf-8') as f:
    lang = f.read()

# Keys to add to each language after 'flat_btn' line
MISSING = {
    'fr': {
        'anchor': "flat_btn: 'Aplatir et télécharger', flat_success: 'Formulaire aplati !'",
        'keys': "\n    flat_hint: 'PDF avec champs de formulaire interactifs',\n    err_generic: 'Une erreur est survenue. Vérifiez que le fichier est un PDF valide.',\n    page_count: 'page(s)',",
    },
    'en': {
        'anchor': "flat_btn: 'Flatten & Download', flat_success: 'Form flattened!'",
        'keys': "\n    flat_hint: 'PDF with fillable form fields',\n    err_generic: 'An error occurred. Make sure the file is a valid PDF.',\n    page_count: 'page(s)',",
    },
    'es_extra': {
        'anchor': "  html2pdf_title: 'HTML a PDF'",
        'keys': "\n  html2pdf_hint_text: 'Se admiten estilos en línea y etiquetas comunes.',\n  scan_clear: 'Borrar todo',",
    },
    'es': {
        'anchor': "  flat_btn: 'Aplanar y descargar', flat_success: '¡Formulario aplanado!'",
        'keys': "\n  flat_hint: 'PDF con campos de formulario interactivos',\n  err_generic: 'Se ha producido un error. Asegúrate de que el archivo es un PDF válido.',\n  page_count: 'página(s)',",
    },
    'de': {
        'anchor': "  flat_btn: 'Reduzieren & herunterladen', flat_success: 'Formular reduziert!'",
        'keys': "\n  flat_hint: 'PDF mit ausfüllbaren Formularfeldern',\n  err_generic: 'Ein Fehler ist aufgetreten. Stelle sicher, dass die Datei ein gültiges PDF ist.',\n  page_count: 'Seite(n)',",
    },
    'pt': {
        'anchor': "  flat_btn: 'Achatar e baixar', flat_success: 'Formulário achatado!'",
        'keys': "\n  flat_hint: 'PDF com campos de formulário interativos',\n  err_generic: 'Ocorreu um erro. Certifique-se de que o ficheiro é um PDF válido.',\n  page_count: 'página(s)',",
    },
}

for lang_id, info in MISSING.items():
    anchor = info['anchor']
    keys = info['keys']
    if anchor in lang and 'flat_hint' not in lang[lang.find(anchor):lang.find(anchor)+200]:
        lang = lang.replace(anchor, anchor + keys, 1)
        print(f'OK lang.js: {lang_id}')
    elif anchor not in lang:
        print(f'WARNING: anchor not found for {lang_id}')

with open(os.path.join(DIR, 'js', 'lang.js'), 'w', encoding='utf-8') as f:
    f.write(lang)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Add page count to flatten-forms, remove-annotations, unlock
#    (PDF-input tools that don't show page count after load)
# ─────────────────────────────────────────────────────────────────────────────
PDF_TOOLS_NEED_COUNT = ['flatten-forms.html', 'remove-annotations.html', 'unlock.html']

PAGE_COUNT_JS = """async function getPageCount(f){
  try{
    const b=await f.slice(0,Math.min(f.size,500000)).arrayBuffer();
    const doc=await PDFLib.PDFDocument.load(b,{ignoreEncryption:true});
    return doc.getPageCount();
  }catch(e){return null;}
}"""

for fn in PDF_TOOLS_NEED_COUNT:
    fpath = os.path.join(DIR, fn)
    if not os.path.exists(fpath): continue
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()

    if 'getPageCount' in html:
        print(f'SKIP (already has pageCount): {fn}')
        continue

    # Replace the sync loadFile with an async version that shows page count
    old_load = """function loadFile(f){
  if(!f||f.type!=='application/pdf')return;
  file=f;
  document.getElementById('fileName').textContent=f.name;
  document.getElementById('fileMeta').textContent=fmtSize(f.size);
  document.getElementById('fileInfo').style.display='block';
  dz.style.display='none';
  document.getElementById('processBtn').disabled=false;
}"""
    new_load = PAGE_COUNT_JS + """
async function loadFile(f){
  if(!f||f.type!=='application/pdf')return;
  file=f;
  document.getElementById('fileName').textContent=f.name;
  document.getElementById('fileMeta').textContent=fmtSize(f.size);
  document.getElementById('fileInfo').style.display='block';
  dz.style.display='none';
  document.getElementById('processBtn').disabled=false;
  const n=await getPageCount(f);
  if(n) document.getElementById('fileMeta').textContent=fmtSize(f.size)+' · '+n+' '+t('page_count');
}"""

    if old_load in html:
        html = html.replace(old_load, new_load, 1)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'OK page count: {fn}')
    else:
        print(f'WARNING: loadFile pattern not found in {fn}')

# ─────────────────────────────────────────────────────────────────────────────
# 3. Replace alert() with translated error div in all tool pages
# ─────────────────────────────────────────────────────────────────────────────
ERROR_DIV = '<div class="error-box" id="errorBox" style="display:none;background:#FEF2F2;border:1.5px solid #FECACA;border-radius:10px;padding:12px 16px;margin:12px 0;color:#DC2626;font-size:.9rem;" role="alert"><strong>⚠ </strong><span id="errorMsg"></span></div>'
SHOW_ERROR_FN = """function showError(msg){
  const box=document.getElementById('errorBox');
  if(box){document.getElementById('errorMsg').textContent=msg;box.style.display='block';}
  else{alert(msg);}
}"""

non_tools = {'index.html','faq.html','contact.html','a-propos.html','mentions-legales.html','politique-confidentialite.html','cgu.html','404.html'}
fixed_errors = 0

for fn in sorted(os.listdir(DIR)):
    if not fn.endswith('.html') or fn in non_tools: continue
    fpath = os.path.join(DIR, fn)
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()

    changed = False

    # Add error div before processBtn if not present
    if 'errorBox' not in html and 'processBtn' in html:
        html = html.replace(
            '<button class="action-btn" id="processBtn"',
            ERROR_DIV + '\n  <button class="action-btn" id="processBtn"',
            1
        )
        changed = True

    # Add showError function after COMMON_JS block (after btnRemove listener)
    if 'showError' not in html and 'processBtn' in html:
        html = html.replace(
            'document.getElementById(\'processBtn\').addEventListener(\'click\'',
            SHOW_ERROR_FN + '\ndocument.getElementById(\'processBtn\').addEventListener(\'click\'',
            1
        )
        changed = True

    # Replace alert('Error: ... with showError(t('err_generic'))
    # Keep specific errors but use the box
    html = re.sub(
        r"alert\('Error: '\+e\.message\)",
        "showError(t('err_generic')+' ('+e.message+')')",
        html
    )

    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(html)
        fixed_errors += 1

print(f'OK error boxes: {fixed_errors} pages updated')

# ─────────────────────────────────────────────────────────────────────────────
# 4. Add CSS for error box
# ─────────────────────────────────────────────────────────────────────────────
css_path = os.path.join(DIR, 'css', 'style.css')
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()
if 'error-box' not in css:
    css += '\n.error-box{animation:fadeIn .2s ease;}\n'
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(css)
    print('OK CSS: error-box animation added')

print('\nAll done.')
