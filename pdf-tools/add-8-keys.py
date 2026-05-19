# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('js/lang.js', 'r', encoding='utf-8') as f:
    lang = f.read()

FR_ADD = (
    "    booklet_info: 'Pages complétées automatiquement pour être un multiple de 4',\n"
    "    iblank_pos: 'Insérer après la page',\n"
    "    iblank_pos_hint: '(0 = avant la première page)',\n"
    "    nup_layout: 'Disposition',\n"
    "    nup_2up: '2 pages par feuille',\n"
    "    nup_4up: '4 pages par feuille',\n"
    "    ocr_hint: 'PDF scanné ou basé sur image',\n"
    "    ocr_dl: 'Télécharger .txt',\n"
    "    redact_clear_page: 'Effacer cette page',\n"
)

EN_ADD = (
    "    booklet_info: 'Pages auto-padded to a multiple of 4',\n"
    "    iblank_pos: 'Insert after page',\n"
    "    iblank_pos_hint: '(0 = before first page)',\n"
    "    nup_layout: 'Layout',\n"
    "    nup_2up: '2 pages per sheet',\n"
    "    nup_4up: '4 pages per sheet',\n"
    "    ocr_hint: 'Scanned or image-based PDF',\n"
    "    ocr_dl: 'Download .txt',\n"
    "    redact_clear_page: 'Clear this page',\n"
)

ES_ADD = (
    "  booklet_info: 'Páginas completadas automáticamente para ser múltiplo de 4',\n"
    "  iblank_pos: 'Insertar después de la página',\n"
    "  iblank_pos_hint: '(0 = antes de la primera página)',\n"
    "  nup_layout: 'Disposición',\n"
    "  nup_2up: '2 páginas por hoja',\n"
    "  nup_4up: '4 páginas por hoja',\n"
    "  ocr_hint: 'PDF escaneado o basado en imagen',\n"
    "  ocr_dl: 'Descargar .txt',\n"
    "  redact_clear_page: 'Limpiar esta página',\n"
)

DE_ADD = (
    "  booklet_info: 'Seiten werden automatisch auf ein Vielfaches von 4 aufgefüllt',\n"
    "  iblank_pos: 'Nach Seite einfügen',\n"
    "  iblank_pos_hint: '(0 = vor der ersten Seite)',\n"
    "  nup_layout: 'Layout',\n"
    "  nup_2up: '2 Seiten pro Blatt',\n"
    "  nup_4up: '4 Seiten pro Blatt',\n"
    "  ocr_hint: 'Gescanntes oder bildbasiertes PDF',\n"
    "  ocr_dl: '.txt herunterladen',\n"
    "  redact_clear_page: 'Diese Seite leeren',\n"
)

PT_ADD = (
    "  booklet_info: 'Páginas preenchidas automaticamente para serem múltiplo de 4',\n"
    "  iblank_pos: 'Inserir após a página',\n"
    "  iblank_pos_hint: '(0 = antes da primeira página)',\n"
    "  nup_layout: 'Disposição',\n"
    "  nup_2up: '2 páginas por folha',\n"
    "  nup_4up: '4 páginas por folha',\n"
    "  ocr_hint: 'PDF digitalizado ou baseado em imagem',\n"
    "  ocr_dl: 'Transferir .txt',\n"
    "  redact_clear_page: 'Limpar esta página',\n"
)

# Insert FR keys before 'en :' marker
en_marker_idx = lang.find('  en :')
if en_marker_idx == -1:
    en_marker_idx = lang.find('  en:')
lang = lang[:en_marker_idx] + FR_ADD + '\n' + lang[en_marker_idx:]
print('FR: inserted')

EN_CLOSE = '  }\n};\n\n// ===== Spanish'
ES_CLOSE = '\n};\n\n// ===== German'
DE_CLOSE = '\n};\n\n// ===== Portuguese'
PT_CLOSE = '\n};\n\nconst LANGS'

if EN_CLOSE in lang:
    lang = lang.replace(EN_CLOSE, EN_ADD + EN_CLOSE, 1)
    print('EN: inserted')
else:
    print('WARNING: EN close not found')

if ES_CLOSE in lang:
    lang = lang.replace(ES_CLOSE, '\n' + ES_ADD + '};\n\n// ===== German', 1)
    print('ES: inserted')
else:
    print('WARNING: ES close not found')

if DE_CLOSE in lang:
    lang = lang.replace(DE_CLOSE, '\n' + DE_ADD + '};\n\n// ===== Portuguese', 1)
    print('DE: inserted')
else:
    print('WARNING: DE close not found')

if PT_CLOSE in lang:
    lang = lang.replace(PT_CLOSE, '\n' + PT_ADD + '};\n\nconst LANGS', 1)
    print('PT: inserted')
else:
    print('WARNING: PT close not found')

with open('js/lang.js', 'w', encoding='utf-8') as f:
    f.write(lang)
print('Done.')
