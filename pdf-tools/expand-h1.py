"""Expand short H1 tags on all tool pages to keyword-rich versions."""
import re, os

H1_MAP = {
    'merge.html':             ('Merge PDF Files',           'Merge PDF Free Online — Combine Multiple PDFs into One'),
    'split.html':             ('Split a PDF',               'Split PDF Free Online — Extract Pages or Separate Each Page'),
    'compress.html':          ('Compress a PDF',            'Compress PDF Free Online — Reduce File Size Without Losing Quality'),
    'rotate.html':            ('Rotate a PDF',              'Rotate PDF Pages Free Online — Fix Orientation in Seconds'),
    'watermark.html':         ('PDF Watermark',             'Add Watermark to PDF Free Online — Text & Image Watermarks'),
    'sign.html':              ('Sign a PDF',                'Sign PDF Free Online — Add Your Digital Signature'),
    'protect.html':           ('Protect a PDF',             'Protect PDF with Password Free Online — Encrypt & Lock Your PDF'),
    'unlock.html':            ('Unlock a PDF',              'Unlock PDF Free Online — Remove Password Protection'),
    'crop.html':              ('Crop a PDF',                'Crop PDF Pages Free Online — Trim Edges to Any Size'),
    'resize.html':            ('Resize a PDF',              'Resize PDF Pages Free Online — Change Size to A4, Letter & More'),
    'reorder.html':           ('Reorder PDF Pages',         'Reorder PDF Pages Free Online — Drag & Drop to Rearrange'),
    'reverse.html':           ('Reverse PDF Pages',         'Reverse PDF Page Order Free Online — Flip Document Pages'),
    'interleave.html':        ('Interleave PDF Pages',      'Interleave PDF Pages Free Online — Merge Odd & Even Page Sets'),
    'repair.html':            ('Repair a PDF',              'Repair PDF Free Online — Fix Corrupted & Damaged Files'),
    'grayscale.html':         ('PDF to Grayscale',          'PDF to Grayscale Free Online — Convert Color PDF to Black & White'),
    'word-to-pdf.html':       ('Word to PDF',               'Word to PDF Free Online — Convert DOCX to PDF in Seconds'),
    'excel-to-pdf.html':      ('Excel to PDF',              'Excel to PDF Free Online — Convert XLSX Spreadsheets Instantly'),
    'img-to-pdf.html':        ('Image to PDF',              'Image to PDF Free Online — Convert JPG, PNG & WebP to PDF'),
    'html-to-pdf.html':       ('HTML to PDF',               'HTML to PDF Free Online — Convert Web Pages to PDF'),
    'extract-text.html':      ('Extract Text from PDF',     'Extract Text from PDF Free Online — Copy PDF Content as TXT'),
    'remove-metadata.html':   ('Remove PDF Metadata',       'Remove PDF Metadata Free Online — Strip Hidden Data & Author Info'),
    'delete-pages.html':      ('Delete PDF Pages',          'Delete PDF Pages Free Online — Remove Unwanted Pages Instantly'),
    'scan-to-pdf.html':       ('Scan to PDF',               'Scan to PDF Free Online — Capture Documents with Your Camera'),
    'header-footer.html':     ('Header & Footer PDF',       'Add Header & Footer to PDF Free Online — Custom Text & Page Numbers'),
    'page-numbers.html':      ('Add Page Numbers to PDF',   'Add Page Numbers to PDF Free Online — Customize Style & Position'),
    'duplicate-pages.html':   ('Duplicate PDF Pages',       'Duplicate PDF Pages Free Online — Copy & Repeat Pages'),
    'pdfa.html':              ('PDF to PDF/A',              'PDF to PDF/A Free Online — Convert for Long-Term Archiving'),
    'flatten-forms.html':     ('Flatten PDF Forms Free Online', 'Flatten PDF Forms Free Online — Make Form Fields Permanent'),
    'insert-blank.html':      ('Insert Blank Pages into PDF', 'Insert Blank Pages into PDF Free Online — Add Empty Pages Anywhere'),
    'booklet.html':           ('PDF Booklet — Print & Fold', 'PDF Booklet Free Online — Impose Pages for Print & Fold'),
    'n-up.html':              None,  # already has good H1
    'redact.html':            None,  # already has good H1
    'crop-margins.html':      ('Crop White Margins from PDF', 'Crop White Margins from PDF Free Online — Auto-Detect & Remove Borders'),
    'remove-annotations.html':('Remove PDF Annotations',    'Remove PDF Annotations Free Online — Delete Comments & Markups'),
    'pdf-to-img.html':        ('PDF to Images',             'PDF to Image Free Online — Export Pages as JPG or PNG'),
    'thumbnails.html':        None,  # let's check
    'ocr.html':               None,  # already long
}

patched = 0
skipped = []

for fname, mapping in H1_MAP.items():
    if not os.path.exists(fname):
        skipped.append(f'{fname}: file not found')
        continue
    if mapping is None:
        continue  # already good

    old_h1, new_h1 = mapping
    content = open(fname, encoding='utf-8').read()

    # Find H1 with this text (handle data-t attributes too)
    pattern = re.compile(r'(<h1[^>]*>)' + re.escape(old_h1) + r'(</h1>)')
    if not pattern.search(content):
        skipped.append(f'{fname}: H1 "{old_h1}" not found')
        continue

    new_content = pattern.sub(r'\g<1>' + new_h1 + r'\g<2>', content, count=1)
    open(fname, 'w', encoding='utf-8').write(new_content)
    patched += 1
    print(f'OK  {fname}')

print(f'\n{patched} patched, {len(skipped)} issues:')
for s in skipped:
    print(f'  {s}')
