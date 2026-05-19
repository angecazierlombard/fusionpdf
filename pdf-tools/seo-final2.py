import re, os

DIR = r"c:\Documents\pdf-tools"

# ─────────────────────────────────────────────────────────────────────────────
# 1. Add missing redirects to netlify.toml
# ─────────────────────────────────────────────────────────────────────────────
missing_redirects = [
    'word-to-pdf', 'excel-to-pdf', 'img-to-pdf', 'pdf-to-img',
    'html-to-pdf', 'extract-text', 'remove-metadata', 'delete-pages',
    'scan-to-pdf', 'header-footer', 'page-numbers', 'duplicate-pages',
    'pdfa', 'a-propos', 'mentions-legales', 'politique-confidentialite', 'cgu',
]

redirect_block = '\n'
for slug in missing_redirects:
    redirect_block += f"""
[[redirects]]
  from = "/{slug}"
  to = "/{slug}.html"
  status = 301
"""

toml_path = os.path.join(DIR, 'netlify.toml')
with open(toml_path, 'r', encoding='utf-8') as f:
    toml = f.read()
toml += redirect_block
with open(toml_path, 'w', encoding='utf-8') as f:
    f.write(toml)
print(f"OK: {len(missing_redirects)} redirects added to netlify.toml")

# ─────────────────────────────────────────────────────────────────────────────
# 2. Extract EN translations for sub-descriptions from lang.js
# ─────────────────────────────────────────────────────────────────────────────
with open(os.path.join(DIR, 'js', 'lang.js'), 'r', encoding='utf-8') as f:
    lang_content = f.read()

lines = lang_content.split('\n')
start = next(i for i, l in enumerate(lines) if '  en: {' in l)
depth = 0
end = start
for i, l in enumerate(lines[start:], start):
    depth += l.count('{') - l.count('}')
    if depth <= 0 and i > start:
        end = i
        break

en_block = '\n'.join(lines[start:end+1])
pattern = re.compile(r"([a-zA-Z0-9_]+):\s*'((?:[^'\\]|\\.)*?)'")
EN = {k: v for k, v in pattern.findall(en_block)}

# ─────────────────────────────────────────────────────────────────────────────
# 3. Fix sub-description fallback text + add preconnect + hreflang on all pages
# ─────────────────────────────────────────────────────────────────────────────
TOOL_PAGES = {
    'index.html':           ('https://fusionpdf.pro/', None, None),
    'merge.html':           ('https://fusionpdf.pro/merge.html', 'merge_sub', None),
    'split.html':           ('https://fusionpdf.pro/split.html', 'split_sub', None),
    'compress.html':        ('https://fusionpdf.pro/compress.html', 'compress_sub', None),
    'rotate.html':          ('https://fusionpdf.pro/rotate.html', 'rotate_sub', None),
    'watermark.html':       ('https://fusionpdf.pro/watermark.html', 'wm_sub', None),
    'page-numbers.html':    ('https://fusionpdf.pro/page-numbers.html', 'pn_sub', None),
    'crop.html':            ('https://fusionpdf.pro/crop.html', 'crop_sub', None),
    'resize.html':          ('https://fusionpdf.pro/resize.html', 'resize_sub', None),
    'protect.html':         ('https://fusionpdf.pro/protect.html', 'protect_sub', None),
    'unlock.html':          ('https://fusionpdf.pro/unlock.html', 'unlock_sub', None),
    'sign.html':            ('https://fusionpdf.pro/sign.html', 'sign_sub', None),
    'word-to-pdf.html':     ('https://fusionpdf.pro/word-to-pdf.html', 'word2pdf_sub', None),
    'excel-to-pdf.html':    ('https://fusionpdf.pro/excel-to-pdf.html', 'excel2pdf_sub', None),
    'img-to-pdf.html':      ('https://fusionpdf.pro/img-to-pdf.html', 'img2pdf_sub', None),
    'pdf-to-img.html':      ('https://fusionpdf.pro/pdf-to-img.html', 'pdf2img_sub', None),
    'html-to-pdf.html':     ('https://fusionpdf.pro/html-to-pdf.html', 'html2pdf_sub', None),
    'extract-text.html':    ('https://fusionpdf.pro/extract-text.html', 'extxt_sub', None),
    'remove-metadata.html': ('https://fusionpdf.pro/remove-metadata.html', 'meta_sub', None),
    'repair.html':          ('https://fusionpdf.pro/repair.html', 'repair_sub', None),
    'reorder.html':         ('https://fusionpdf.pro/reorder.html', 'reorder_sub', None),
    'reverse.html':         ('https://fusionpdf.pro/reverse.html', 'reverse_sub', None),
    'interleave.html':      ('https://fusionpdf.pro/interleave.html', 'il_sub', None),
    'delete-pages.html':    ('https://fusionpdf.pro/delete-pages.html', 'dp_sub', None),
    'scan-to-pdf.html':     ('https://fusionpdf.pro/scan-to-pdf.html', 'scan_sub', None),
    'header-footer.html':   ('https://fusionpdf.pro/header-footer.html', 'hf_sub', None),
    'grayscale.html':       ('https://fusionpdf.pro/grayscale.html', 'gray_sub', None),
    'duplicate-pages.html': ('https://fusionpdf.pro/duplicate-pages.html', 'dup_sub', None),
    'pdfa.html':            ('https://fusionpdf.pro/pdfa.html', 'pdfa_sub', None),
    'faq.html':             ('https://fusionpdf.pro/faq.html', None, None),
    'contact.html':         ('https://fusionpdf.pro/contact.html', None, None),
}

PRECONNECT = (
    '  <link rel="preconnect" href="https://unpkg.com">\n'
    '  <link rel="preconnect" href="https://cdnjs.cloudflare.com">\n'
)

fixed_sub = 0
fixed_preconnect = 0
fixed_hreflang = 0

for filename, (page_url, sub_key, _) in TOOL_PAGES.items():
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()

    # 3a. Fix sub-description fallback text to English
    if sub_key and sub_key in EN:
        en_text = EN[sub_key]
        # Replace the fallback text inside the data-t element
        new_html = re.sub(
            rf'(<p\s[^>]*data-t="{re.escape(sub_key)}"[^>]*>)[^<]*(</p>)',
            lambda m: m.group(1) + en_text + m.group(2),
            html
        )
        if new_html != html:
            fixed_sub += 1
            html = new_html

    # 3b. Add preconnect hints after <meta charset if not already present
    if 'preconnect' not in html and 'unpkg.com' in html:
        html = html.replace(
            '<meta charset="UTF-8">',
            '<meta charset="UTF-8">\n' + PRECONNECT.rstrip()
        )
        fixed_preconnect += 1

    # 3c. Add hreflang self-referencing after canonical tag
    if 'hreflang' not in html and 'canonical' in html:
        hreflang = (
            f'<link rel="alternate" hreflang="en" href="{page_url}">\n'
            f'  <link rel="alternate" hreflang="x-default" href="{page_url}">'
        )
        html = re.sub(
            r'(<link rel="canonical"[^>]+>)',
            r'\1\n  ' + hreflang,
            html, count=1
        )
        fixed_hreflang += 1

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(html)

print(f"OK: sub-description fallback fixed to English: {fixed_sub} pages")
print(f"OK: preconnect hints added: {fixed_preconnect} pages")
print(f"OK: hreflang self-referencing added: {fixed_hreflang} pages")
print("Done.")
