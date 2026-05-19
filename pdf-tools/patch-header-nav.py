#!/usr/bin/env python3
# patch-header-nav.py — inserts header nav into all HTML files

import os, glob

NAV_HTML = '''    <nav class="header-nav">
      <a href="merge.html" class="hn-link" data-t="nav_merge">Fusionner PDF</a>
      <a href="split.html" class="hn-link" data-t="nav_split">Diviser PDF</a>
      <a href="compress.html" class="hn-link" data-t="nav_compress">Compresser PDF</a>
      <div class="hn-drop">
        <span class="hn-link hn-drop-btn" data-t="nav_convert">Convertir</span>
        <div class="hn-drop-menu">
          <a href="img-to-pdf.html" data-t="nav_img2pdf">Image → PDF</a>
          <a href="word-to-pdf.html" data-t="nav_word2pdf">Word → PDF</a>
          <a href="excel-to-pdf.html" data-t="nav_excel2pdf">Excel → PDF</a>
          <a href="html-to-pdf.html" data-t="nav_html2pdf">HTML → PDF</a>
          <a href="pdf-to-img.html" data-t="nav_pdf2img">PDF → Image</a>
        </div>
      </div>
      <a href="index.html" class="hn-link hn-all" data-t="nav_all_tools">Tous les outils PDF</a>
    </nav>'''

ANCHOR = '    <select class="lang-btn" id="langSel"'

html_dir = os.path.dirname(__file__)
patched = 0
skipped = 0

for html_file in glob.glob(os.path.join(html_dir, '*.html')):
    name = os.path.basename(html_file)
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'header-nav' in content:
        skipped += 1
        continue

    if ANCHOR not in content:
        print(f'  SKIP (no anchor): {name}')
        skipped += 1
        continue

    content = content.replace(ANCHOR, NAV_HTML + '\n' + ANCHOR, 1)

    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(content)
    patched += 1
    print(f'  Patched: {name}')

print(f'\nDone — {patched} patched, {skipped} skipped.')
