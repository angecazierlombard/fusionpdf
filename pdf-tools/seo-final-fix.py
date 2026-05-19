import re, os, json

DIR = r"c:\Documents\pdf-tools"

# ─────────────────────────────────────────────────────────────────────────────
# 1. Add gray_* keys to lang.js in all 5 languages
# ─────────────────────────────────────────────────────────────────────────────
gray_fr = ("    gray_title: 'PDF niveaux de gris', gray_sub: 'Convertissez toutes les pages en niveaux de gris pour économiser l\\'encre à l\\'impression.',\n"
           "    gray_quality: 'Qualité de rendu', gray_mode: 'Mode', gray_mode_gray: 'Niveaux de gris', gray_mode_bw: 'Noir & blanc pur',\n"
           "    gray_btn: 'Convertir en niveaux de gris', gray_success: 'PDF converti en niveaux de gris !',")

gray_en = ("    gray_title: 'PDF to Grayscale', gray_sub: 'Convert all pages to grayscale to save ink when printing.',\n"
           "    gray_quality: 'Rendering quality', gray_mode: 'Mode', gray_mode_gray: 'Grayscale', gray_mode_bw: 'Pure black & white',\n"
           "    gray_btn: 'Convert to grayscale', gray_success: 'PDF converted to grayscale!',")

gray_es = ("  gray_title: 'PDF a escala de grises', gray_sub: 'Convierte todas las páginas a escala de grises para ahorrar tinta.',\n"
           "  gray_quality: 'Calidad de renderizado', gray_mode: 'Modo', gray_mode_gray: 'Escala de grises', gray_mode_bw: 'Blanco y negro puro',\n"
           "  gray_btn: 'Convertir a escala de grises', gray_success: '¡PDF convertido a escala de grises!',")

gray_de = ("  gray_title: 'PDF zu Graustufen', gray_sub: 'Wandle alle Seiten in Graustufen um, um Tinte zu sparen.',\n"
           "  gray_quality: 'Renderqualität', gray_mode: 'Modus', gray_mode_gray: 'Graustufen', gray_mode_bw: 'Reines Schwarz-Weiß',\n"
           "  gray_btn: 'In Graustufen konvertieren', gray_success: 'PDF in Graustufen konvertiert!',")

gray_pt = ("  gray_title: 'PDF para tons de cinza', gray_sub: 'Converte todas as páginas para tons de cinza para economizar tinta.',\n"
           "  gray_quality: 'Qualidade de renderização', gray_mode: 'Modo', gray_mode_gray: 'Tons de cinza', gray_mode_bw: 'Preto e branco puro',\n"
           "  gray_btn: 'Converter para tons de cinza', gray_success: 'PDF convertido para tons de cinza!',")

lang_path = os.path.join(DIR, 'js', 'lang.js')
with open(lang_path, 'r', encoding='utf-8') as f:
    lang = f.read()

# Insert before each cat_all anchor
lang = lang.replace(
    "        cat_all: 'Tout',",
    gray_fr + "\n        cat_all: 'Tout',", 1)
lang = lang.replace(
    "        cat_all: 'All',",
    gray_en + "\n        cat_all: 'All',", 1)
lang = lang.replace(
    "      cat_all: 'Todo',",
    gray_es + "\n      cat_all: 'Todo',", 1)
lang = lang.replace(
    "      cat_all: 'Alle',",
    gray_de + "\n      cat_all: 'Alle',", 1)
lang = lang.replace(
    "      cat_all: 'Tudo',",
    gray_pt + "\n      cat_all: 'Tudo',", 1)

with open(lang_path, 'w', encoding='utf-8') as f:
    f.write(lang)
print("✓ gray_* keys added to lang.js")

# ─────────────────────────────────────────────────────────────────────────────
# 2. Fix H1 fallback text to English + fix og:locale alternates on all tool pages
# ─────────────────────────────────────────────────────────────────────────────
# Map data-t key → English fallback text
H1_EN = {
    'split_title':    'Split a PDF',
    'compress_title': 'Compress a PDF',
    'rotate_title':   'Rotate a PDF',
    'wm_title':       'PDF Watermark',
    'crop_title':     'Crop a PDF',
    'resize_title':   'Resize a PDF',
    'protect_title':  'Protect a PDF',
    'unlock_title':   'Unlock a PDF',
    'sign_title':     'Sign a PDF',
    'pdf2img_title':  'PDF to Images',
    'img2pdf_title':  'Image to PDF',
    'word2pdf_title': 'Word to PDF',
    'excel2pdf_title':'Excel to PDF',
    'html2pdf_title': 'HTML to PDF',
    'extxt_title':    'Extract Text from PDF',
    'scan_title':     'Scan to PDF',
    'repair_title':   'Repair a PDF',
    'pdfa_title':     'PDF to PDF/A',
    'gray_title':     'PDF to Grayscale',
    'dp_title':       'Delete PDF Pages',
    'dup_title':      'Duplicate PDF Pages',
    'hf_title':       'Header & Footer PDF',
    'il_title':       'Interleave PDF Pages',
    'pn_title':       'Add Page Numbers to PDF',
    'meta_title':     'Remove PDF Metadata',
    'reorder_title':  'Reorder PDF Pages',
    'reverse_title':  'Reverse PDF Pages',
}

# Map file → (url, page name for breadcrumb)
PAGES = {
    'merge.html':          ('https://fusionpdf.pro/merge.html',        'Merge PDF'),
    'split.html':          ('https://fusionpdf.pro/split.html',        'Split PDF'),
    'compress.html':       ('https://fusionpdf.pro/compress.html',     'Compress PDF'),
    'rotate.html':         ('https://fusionpdf.pro/rotate.html',       'Rotate PDF'),
    'watermark.html':      ('https://fusionpdf.pro/watermark.html',    'PDF Watermark'),
    'page-numbers.html':   ('https://fusionpdf.pro/page-numbers.html', 'Page Numbers'),
    'crop.html':           ('https://fusionpdf.pro/crop.html',         'Crop PDF'),
    'resize.html':         ('https://fusionpdf.pro/resize.html',       'Resize PDF'),
    'protect.html':        ('https://fusionpdf.pro/protect.html',      'Protect PDF'),
    'unlock.html':         ('https://fusionpdf.pro/unlock.html',       'Unlock PDF'),
    'sign.html':           ('https://fusionpdf.pro/sign.html',         'Sign PDF'),
    'word-to-pdf.html':    ('https://fusionpdf.pro/word-to-pdf.html',  'Word to PDF'),
    'excel-to-pdf.html':   ('https://fusionpdf.pro/excel-to-pdf.html', 'Excel to PDF'),
    'img-to-pdf.html':     ('https://fusionpdf.pro/img-to-pdf.html',   'Image to PDF'),
    'pdf-to-img.html':     ('https://fusionpdf.pro/pdf-to-img.html',   'PDF to Image'),
    'html-to-pdf.html':    ('https://fusionpdf.pro/html-to-pdf.html',  'HTML to PDF'),
    'extract-text.html':   ('https://fusionpdf.pro/extract-text.html', 'Extract Text'),
    'remove-metadata.html':('https://fusionpdf.pro/remove-metadata.html','Remove Metadata'),
    'repair.html':         ('https://fusionpdf.pro/repair.html',       'Repair PDF'),
    'reorder.html':        ('https://fusionpdf.pro/reorder.html',      'Reorder Pages'),
    'reverse.html':        ('https://fusionpdf.pro/reverse.html',      'Reverse Pages'),
    'interleave.html':     ('https://fusionpdf.pro/interleave.html',   'Interleave Pages'),
    'delete-pages.html':   ('https://fusionpdf.pro/delete-pages.html', 'Delete Pages'),
    'scan-to-pdf.html':    ('https://fusionpdf.pro/scan-to-pdf.html',  'Scan to PDF'),
    'header-footer.html':  ('https://fusionpdf.pro/header-footer.html','Header & Footer'),
    'grayscale.html':      ('https://fusionpdf.pro/grayscale.html',    'PDF to Grayscale'),
    'duplicate-pages.html':('https://fusionpdf.pro/duplicate-pages.html','Duplicate Pages'),
    'pdfa.html':           ('https://fusionpdf.pro/pdfa.html',         'PDF to PDF/A'),
}

OG_ALTS = (
    '<meta property="og:locale:alternate" content="fr_FR">\n'
    '  <meta property="og:locale:alternate" content="es_ES">\n'
    '  <meta property="og:locale:alternate" content="de_DE">\n'
    '  <meta property="og:locale:alternate" content="pt_PT">'
)

fixed_h1 = 0
fixed_og = 0
fixed_bc = 0

for filename, (page_url, page_name) in PAGES.items():
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()

    # 2a. Fix H1 fallback text
    def fix_h1(m):
        key = m.group(1)
        en_text = H1_EN.get(key, '')
        if en_text:
            return f'<h1 data-t="{key}">{en_text}</h1>'
        return m.group(0)

    new_html = re.sub(r'<h1 data-t="([^"]+)">[^<]+</h1>', fix_h1, html)
    if new_html != html:
        fixed_h1 += 1
        html = new_html

    # 2b. Fix og:locale alternates (add ES, DE, PT if missing)
    if 'og:locale:alternate' in html and 'es_ES' not in html:
        html = html.replace(
            '<meta property="og:locale:alternate" content="fr_FR">',
            OG_ALTS)
        fixed_og += 1

    # 2c. Add BreadcrumbList to existing JSON-LD array if not already present
    if 'BreadcrumbList' not in html and 'application/ld+json' in html:
        breadcrumb = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home",
                 "item": "https://fusionpdf.pro/"},
                {"@type": "ListItem", "position": 2, "name": page_name,
                 "item": page_url}
            ]
        }
        bc_json = json.dumps(breadcrumb, ensure_ascii=False)
        # Inject as a separate <script type="application/ld+json"> block
        # Find the last existing ld+json closing tag and insert after it
        insert_after = '</script>'
        last_idx = html.rfind('<script type="application/ld+json">')
        close_idx = html.find('</script>', last_idx)
        if close_idx != -1:
            insert_pos = close_idx + len('</script>')
            bc_tag = f'\n  <script type="application/ld+json">{bc_json}</script>'
            html = html[:insert_pos] + bc_tag + html[insert_pos:]
            fixed_bc += 1

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)

print(f"✓ H1 fallback text fixed to English: {fixed_h1} pages")
print(f"✓ og:locale alternates (ES/DE/PT) added: {fixed_og} pages")
print(f"✓ BreadcrumbList JSON-LD added: {fixed_bc} pages")

# ─────────────────────────────────────────────────────────────────────────────
# 3. Fix index.html H1 and og:locale
# ─────────────────────────────────────────────────────────────────────────────
idx = os.path.join(DIR, 'index.html')
with open(idx, 'r', encoding='utf-8') as f:
    html = f.read()

# og:locale fix
if 'og:locale:alternate' in html and 'es_ES' not in html:
    html = html.replace(
        '<meta property="og:locale:alternate" content="fr_FR">',
        OG_ALTS)
    print("✓ index.html og:locale updated")

# BreadcrumbList for home (WebSite already has SearchAction — just skip or add simple one)
if 'BreadcrumbList' not in html:
    # Home doesn't need a breadcrumb trail (it IS the root)
    pass

with open(idx, 'w', encoding='utf-8') as f:
    f.write(html)

print("Done.")
