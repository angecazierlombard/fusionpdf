#!/usr/bin/env python3
# add-nav-keys.py — inserts nav translation keys into each lang block in lang.js

import os

JS_PATH = os.path.join(os.path.dirname(__file__), 'js', 'lang.js')

with open(JS_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

# Keys to insert after each language's `back:` line
BLOCKS = {
    "    back: '← Tous les outils',": """\
    nav_merge: 'Fusionner PDF',
    nav_split: 'Diviser PDF',
    nav_compress: 'Compresser PDF',
    nav_convert: 'Convertir',
    nav_all_tools: 'Tous les outils PDF',
    nav_img2pdf: 'Image → PDF',
    nav_word2pdf: 'Word → PDF',
    nav_excel2pdf: 'Excel → PDF',
    nav_html2pdf: 'HTML → PDF',
    nav_pdf2img: 'PDF → Image',""",

    "    back: '← All tools',": """\
    nav_merge: 'Merge PDF',
    nav_split: 'Split PDF',
    nav_compress: 'Compress PDF',
    nav_convert: 'Convert',
    nav_all_tools: 'All PDF Tools',
    nav_img2pdf: 'Image → PDF',
    nav_word2pdf: 'Word → PDF',
    nav_excel2pdf: 'Excel → PDF',
    nav_html2pdf: 'HTML → PDF',
    nav_pdf2img: 'PDF → Image',""",

    "  back: '← Todas las herramientas',": """\
  nav_merge: 'Fusionar PDF',
  nav_split: 'Dividir PDF',
  nav_compress: 'Comprimir PDF',
  nav_convert: 'Convertir',
  nav_all_tools: 'Todas las herramientas',
  nav_img2pdf: 'Imagen → PDF',
  nav_word2pdf: 'Word → PDF',
  nav_excel2pdf: 'Excel → PDF',
  nav_html2pdf: 'HTML → PDF',
  nav_pdf2img: 'PDF → Imagen',""",

    "  back: '← Alle Werkzeuge',": """\
  nav_merge: 'PDF zusammenführen',
  nav_split: 'PDF teilen',
  nav_compress: 'PDF komprimieren',
  nav_convert: 'Konvertieren',
  nav_all_tools: 'Alle PDF-Tools',
  nav_img2pdf: 'Bild → PDF',
  nav_word2pdf: 'Word → PDF',
  nav_excel2pdf: 'Excel → PDF',
  nav_html2pdf: 'HTML → PDF',
  nav_pdf2img: 'PDF → Bild',""",

    "  back: '← Todas as ferramentas',": """\
  nav_merge: 'Fundir PDF',
  nav_split: 'Dividir PDF',
  nav_compress: 'Comprimir PDF',
  nav_convert: 'Converter',
  nav_all_tools: 'Todas as ferramentas',
  nav_img2pdf: 'Imagem → PDF',
  nav_word2pdf: 'Word → PDF',
  nav_excel2pdf: 'Excel → PDF',
  nav_html2pdf: 'HTML → PDF',
  nav_pdf2img: 'PDF → Imagem',""",

    '  back: "← Tutti gli strumenti",': """\
  nav_merge: "Unire PDF",
  nav_split: "Dividere PDF",
  nav_compress: "Comprimere PDF",
  nav_convert: "Convertire",
  nav_all_tools: "Tutti gli strumenti",
  nav_img2pdf: "Immagine → PDF",
  nav_word2pdf: "Word → PDF",
  nav_excel2pdf: "Excel → PDF",
  nav_html2pdf: "HTML → PDF",
  nav_pdf2img: "PDF → Immagine",""",
}

for anchor, new_keys in BLOCKS.items():
    if anchor not in content:
        print(f'ERROR: anchor not found: {anchor!r}')
        continue
    content = content.replace(anchor, anchor + '\n' + new_keys, 1)
    print(f'Inserted nav keys after lang block')

with open(JS_PATH, 'w', encoding='utf-8') as f:
    f.write(content)

print('\nDone — lang.js updated.')
