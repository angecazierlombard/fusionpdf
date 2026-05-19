import re, os

BASE = "https://fusionpdf.pro"
OG_IMG = f"{BASE}/og-image.png"
DIR = r"c:\Documents\pdf-tools"

PAGES = {
    'index.html':                    ('Free Online PDF Tools — Merge, Split, Convert | FusionPDF',
                                      '28 free online PDF tools. Merge, split, compress, rotate and convert PDFs instantly. No sign-up, no server upload. Your files never leave your device.',
                                      'Free Online PDF Tools — No Sign Up, 100% Private', '/'),
    'merge.html':                    ('Merge PDF Free Online — Combine PDF Files | FusionPDF',
                                      'Merge multiple PDF files into one in seconds. Free, no sign-up, instant. Drag to reorder. Your files stay on your device — nothing is ever uploaded.',
                                      'Merge PDF Free Online — Combine PDF Files', '/merge.html'),
    'split.html':                    ('Split PDF Free — Extract & Separate Pages Online | FusionPDF',
                                      'Split a PDF into separate files or extract specific pages. Free, no sign-up, 100% browser-based. Instant download, no server upload.',
                                      'Split PDF Free — Extract Pages Online', '/split.html'),
    'compress.html':                 ('Compress PDF Free Online — Reduce File Size | FusionPDF',
                                      'Compress PDF files and reduce their size. Choose quality level, preview the result. Free, no sign-up, 100% browser-based. Instant download.',
                                      'Compress PDF Free — Reduce File Size Online', '/compress.html'),
    'rotate.html':                   ('Rotate PDF Pages Free Online — Any Angle | FusionPDF',
                                      'Rotate PDF pages by any angle — 90°, 180°, 270° or a custom degree. Lossless or rasterized. Free, no sign-up, 100% browser-based.',
                                      'Rotate PDF Pages Free — Any Angle, No Sign Up', '/rotate.html'),
    'watermark.html':                ('Add Watermark to PDF Free Online | FusionPDF',
                                      'Add a text watermark to every page of your PDF. Customize opacity, size, angle and color. Free, no sign-up, 100% browser-based.',
                                      'Add Watermark to PDF Free — Custom Text & Color', '/watermark.html'),
    'page-numbers.html':             ('Add Page Numbers to PDF Free Online | FusionPDF',
                                      'Add page numbers to your PDF. Choose position, custom format, font size and color. Free, no sign-up, 100% browser-based. Instant download.',
                                      'Add Page Numbers to PDF Free — Custom Format', '/page-numbers.html'),
    'crop.html':                     ('Crop PDF Pages Free — Remove White Margins | FusionPDF',
                                      'Crop PDF pages to remove white margins or resize the content area. Free, no sign-up, 100% browser-based. Instant download.',
                                      'Crop PDF Pages Free — Remove Margins Online', '/crop.html'),
    'resize.html':                   ('Resize PDF Pages Free — A4, Letter, A3 | FusionPDF',
                                      'Resize PDF pages to A4, A3, Letter, Legal or custom dimensions. Portrait or landscape. Free, no sign-up, 100% browser-based.',
                                      'Resize PDF Free — A4, Letter, Custom Size Online', '/resize.html'),
    'protect.html':                  ('Password Protect PDF Free Online | FusionPDF',
                                      'Add a password to your PDF to restrict access. 100% browser-based — your file is never uploaded to a server. Free, no sign-up, instant.',
                                      'Password Protect PDF Free — Secure Your Files Online', '/protect.html'),
    'unlock.html':                   ('Unlock PDF Free — Remove Password Online | FusionPDF',
                                      'Remove the password from a protected PDF. Free, no sign-up, 100% browser-based. Your file never leaves your device.',
                                      'Unlock PDF Free — Remove Password Online', '/unlock.html'),
    'sign.html':                     ('Sign PDF Online Free — Add Signature | FusionPDF',
                                      'Add your signature to a PDF document. Draw, type or upload your signature. Free, no sign-up, 100% browser-based. Instant download.',
                                      'Sign PDF Free Online — Add Your Signature', '/sign.html'),
    'word-to-pdf.html':              ('Word to PDF Free — Convert DOCX Online | FusionPDF',
                                      'Convert Word .docx files to PDF instantly. Free, no sign-up, no installation required. 100% browser-based. Your documents stay private.',
                                      'Word to PDF Free — Convert DOCX Online, No Sign Up', '/word-to-pdf.html'),
    'excel-to-pdf.html':             ('Excel to PDF Free — Convert XLSX Online | FusionPDF',
                                      'Convert Excel .xlsx spreadsheets to PDF instantly. Free, no sign-up, 100% browser-based. Your files stay on your device.',
                                      'Excel to PDF Free — Convert XLSX Online, No Sign Up', '/excel-to-pdf.html'),
    'img-to-pdf.html':               ('Image to PDF Free — JPG, PNG to PDF Online | FusionPDF',
                                      'Convert JPG, PNG or WebP images to PDF. Add multiple images, reorder, choose size and quality. Free, no sign-up, 100% browser-based.',
                                      'Image to PDF Free — JPG, PNG to PDF Online', '/img-to-pdf.html'),
    'pdf-to-img.html':               ('PDF to Image Free — Convert Pages to JPG/PNG | FusionPDF',
                                      'Convert every PDF page to a high-resolution image. Choose DPI and format. Free, no sign-up, 100% browser-based. Instant download.',
                                      'PDF to Image Free — Convert to JPG/PNG Online', '/pdf-to-img.html'),
    'html-to-pdf.html':              ('HTML to PDF Free — Convert Webpage Online | FusionPDF',
                                      'Convert HTML code to a PDF document instantly. Choose page size and margins. Free, no sign-up, 100% browser-based.',
                                      'HTML to PDF Free — Convert Webpage to PDF Online', '/html-to-pdf.html'),
    'extract-text.html':             ('Extract Text from PDF Free Online | FusionPDF',
                                      'Extract all text content from a PDF and save it as a .txt file. Free, no sign-up, 100% browser-based. Instant result.',
                                      'Extract Text from PDF Free — Get .TXT Online', '/extract-text.html'),
    'remove-metadata.html':          ('Remove PDF Metadata Free — Erase Author & Info | FusionPDF',
                                      'Remove metadata from your PDF: author, title, creation date and more. Free, no sign-up, 100% browser-based. Protect your privacy.',
                                      'Remove PDF Metadata Free — Erase Author & Info', '/remove-metadata.html'),
    'repair.html':                   ('Repair PDF Free Online — Fix Corrupted Files | FusionPDF',
                                      'Try to repair a corrupted or broken PDF. Free, no sign-up, 100% browser-based. Recover your document without uploading it anywhere.',
                                      'Repair PDF Free — Fix Corrupted Files Online', '/repair.html'),
    'reorder.html':                  ('Reorder PDF Pages Free — Drag & Drop Online | FusionPDF',
                                      'Reorder PDF pages with drag and drop. Preview thumbnails, rearrange pages, then download. Free, no sign-up, 100% browser-based.',
                                      'Reorder PDF Pages Free — Drag & Drop Online', '/reorder.html'),
    'reverse.html':                  ('Reverse PDF Page Order Free Online | FusionPDF',
                                      'Reverse the order of all pages in your PDF instantly. Free, no sign-up, 100% browser-based. One click, instant download.',
                                      'Reverse PDF Pages Free — Flip Page Order Online', '/reverse.html'),
    'interleave.html':               ('Interleave PDF Pages Free — Merge Alternating | FusionPDF',
                                      'Merge two PDFs by alternating their pages. Perfect for double-sided scans. Free, no sign-up, 100% browser-based.',
                                      'Interleave PDF Pages Free — Merge Alternating Pages', '/interleave.html'),
    'delete-pages.html':             ('Delete PDF Pages Free Online | FusionPDF',
                                      'Delete specific pages from your PDF. Click pages to select them for removal, then download. Free, no sign-up, 100% browser-based.',
                                      'Delete PDF Pages Free — Remove Pages Online', '/delete-pages.html'),
    'scan-to-pdf.html':              ('Scan to PDF Free — Use Your Camera Online | FusionPDF',
                                      'Scan documents to PDF using your device camera. No app download required. Free, no sign-up, 100% browser-based.',
                                      'Scan to PDF Free — Use Camera, No App Needed', '/scan-to-pdf.html'),
    'header-footer.html':            ('Add Header & Footer to PDF Free Online | FusionPDF',
                                      'Add custom text headers and footers to every PDF page. Choose position, font size and color. Free, no sign-up, 100% browser-based.',
                                      'Add Header & Footer to PDF Free Online', '/header-footer.html'),
    'grayscale.html':                ('PDF to Grayscale Free Online — Save Printing Ink | FusionPDF',
                                      'Convert your PDF to grayscale or pure black & white to save ink when printing. Free, no sign-up, 100% browser-based.',
                                      'PDF to Grayscale Free — Save Ink When Printing', '/grayscale.html'),
    'duplicate-pages.html':          ('Duplicate PDF Pages Free Online | FusionPDF',
                                      'Select pages to duplicate and insert copies right after the originals. Choose number of copies. Free, no sign-up, 100% browser-based.',
                                      'Duplicate PDF Pages Free — Copy Pages Online', '/duplicate-pages.html'),
    'pdfa.html':                     ('Convert PDF to PDF/A Free Online — Archive Ready | FusionPDF',
                                      'Convert your PDF to PDF/A-1b format for long-term archiving. Free, no sign-up, 100% browser-based. Instant compliance check.',
                                      'PDF to PDF/A Free — Archive-Ready Format Online', '/pdfa.html'),
    'a-propos.html':                 ('About FusionPDF — Free & Private Online PDF Tools',
                                      'FusionPDF offers 28 free online PDF tools. All processing is done in your browser — no files are ever uploaded to a server.',
                                      'About FusionPDF — Free PDF Tools, 100% Private', '/a-propos.html'),
    'faq.html':                      ('FAQ — FusionPDF Free Online PDF Tools',
                                      'Frequently asked questions about FusionPDF: how it works, security, supported formats, file size limits and more.',
                                      'FAQ — FusionPDF Free Online PDF Tools', '/faq.html'),
    'contact.html':                  ('Contact — FusionPDF',
                                      'Contact the FusionPDF team for bug reports, feature requests or general questions. We typically respond within 48 hours.',
                                      'Contact — FusionPDF', '/contact.html'),
    'mentions-legales.html':         ('Legal Notice — FusionPDF',
                                      'Legal notice for FusionPDF.pro: publisher information, hosting details and intellectual property rights.',
                                      'Legal Notice — FusionPDF', '/mentions-legales.html'),
    'politique-confidentialite.html':('Privacy Policy — FusionPDF',
                                      'Privacy policy for FusionPDF.pro: no personal data collected, no files uploaded to servers. Full privacy by design.',
                                      'Privacy Policy — FusionPDF', '/politique-confidentialite.html'),
    'cgu.html':                      ('Terms of Use — FusionPDF',
                                      'Terms of use for FusionPDF.pro. Free to use for personal and professional purposes. No account required.',
                                      'Terms of Use — FusionPDF', '/cgu.html'),
}

FAVICON_BLOCK = (
    '<link rel="icon" type="image/svg+xml" href="/favicon.svg">\n'
    '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">\n'
    '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">\n'
    '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n'
    '<link rel="manifest" href="/manifest.json">\n'
    '<meta name="theme-color" content="#4F46E5">'
)

for filename, (title, desc, og_title, path) in PAGES.items():
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        print(f"SKIP {filename}")
        continue

    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    url = BASE + path

    # 1. Change html lang
    content = re.sub(r'(<html[^>]*\blang=")[^"]*(")', r'\1en\2', content)

    # 2. Update <title>
    content = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', content)

    # 3. Update meta description
    content = re.sub(
        r'<meta\s+name="description"\s+content="[^"]*">',
        f'<meta name="description" content="{desc}">',
        content
    )

    # 4. Remove keywords (not useful for modern SEO)
    content = re.sub(r'\n?[ \t]*<meta\s+name="keywords"[^>]*>', '', content)

    # 5. Remove all existing og: and twitter: meta tags
    content = re.sub(r'\n?[ \t]*<meta\s+(?:property="og:|name="twitter:)[^>]*/?>',  '', content)

    # 6. Remove existing canonical, favicon, manifest, theme-color
    content = re.sub(r'\n?[ \t]*<link\s+rel="canonical"[^>]*/?>', '', content)
    content = re.sub(r'\n?[ \t]*<link\s+rel="(?:icon|apple-touch-icon|manifest)"[^>]*/?>',  '', content)
    content = re.sub(r'\n?[ \t]*<meta\s+name="theme-color"[^>]*/?>',  '', content)

    # 7. Build the SEO block to inject
    seo_block = (
        f'<link rel="canonical" href="{url}">\n'
        f'<meta property="og:title" content="{og_title}">\n'
        f'<meta property="og:description" content="{desc}">\n'
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta property="og:image" content="{OG_IMG}">\n'
        f'<meta property="og:locale" content="en_US">\n'
        f'<meta property="og:locale:alternate" content="fr_FR">\n'
        f'<meta property="og:site_name" content="FusionPDF">\n'
        f'<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{og_title}">\n'
        f'<meta name="twitter:description" content="{desc}">\n'
        f'<meta name="twitter:image" content="{OG_IMG}">\n'
        + FAVICON_BLOCK
    )

    # 8. Insert SEO block after <meta name="robots"...>
    robots_tag = re.search(r'<meta\s+name="robots"[^>]*/?>',  content)
    if robots_tag:
        end = robots_tag.end()
        content = content[:end] + '\n' + seo_block + content[end:]
    else:
        # fallback: insert after viewport meta
        vp = re.search(r'<meta\s+name="viewport"[^>]*/?>',  content)
        if vp:
            end = vp.end()
            ins = f'\n<meta name="robots" content="index, follow">\n{seo_block}'
            content = content[:end] + ins + content[end:]

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'OK  {filename}')

print('\nAll done.')
