# -*- coding: utf-8 -*-
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')

DIR = r"c:\Documents\pdf-tools"

# ─────────────────────────────────────────────────────────────────────────────
# DATA: FAQ (2-3 Q&A per tool) + Related tools (4 per tool)
# ─────────────────────────────────────────────────────────────────────────────
TOOLS = {
    'merge.html': {
        'faq': [
            ("How many PDFs can I merge at once?", "There is no hard limit — you can merge as many PDFs as your browser memory allows. In practice, merging up to 20–30 files of normal size works perfectly."),
            ("Does merging PDFs reduce quality?", "No. FusionPDF copies pages directly without re-encoding, so the original quality, fonts, and images are preserved exactly."),
            ("Can I reorder pages before merging?", "Yes — simply drag the file cards to reorder them before clicking Merge. Each file's pages are inserted in the order you set."),
        ],
        'related': [('split.html','file-split','Split PDF'), ('reorder.html','move','Reorder Pages'), ('compress.html','minimize-2','Compress PDF'), ('rotate.html','rotate-cw','Rotate PDF')],
    },
    'split.html': {
        'faq': [
            ("Can I extract just one page from a PDF?", "Yes — select 'Extract specific pages', enter the page number (e.g. 3), and download. Only that page will be in the output PDF."),
            ("What is the difference between Extract and Separate all pages?", "Extract lets you pick specific pages or ranges (e.g. 1-3, 5). Separate splits every page into its own file and packages them in a ZIP."),
            ("Is the original PDF kept after splitting?", "Yes — FusionPDF never modifies your original file. It only reads it and produces a new output."),
        ],
        'related': [('merge.html','git-merge','Merge PDF'), ('delete-pages.html','trash-2','Delete Pages'), ('reorder.html','move','Reorder Pages'), ('extract-text.html','file-text','Extract Text')],
    },
    'compress.html': {
        'faq': [
            ("How does PDF compression work in the browser?", "FusionPDF re-renders each page to a canvas at a reduced quality, then repackages the result. Text PDFs see little gain; image-heavy PDFs can shrink by 50–80%."),
            ("Will compression affect text quality?", "No — text remains perfectly sharp because it is not re-encoded as an image. Only embedded images are compressed."),
            ("What compression level should I choose?", "Medium is the best balance. High compression is ideal for sharing or email. Low compression is best when image quality matters."),
        ],
        'related': [('remove-metadata.html','shield-off','Remove Metadata'), ('grayscale.html','contrast','Grayscale PDF'), ('pdfa.html','archive','PDF/A'), ('repair.html','wrench','Repair PDF')],
    },
    'rotate.html': {
        'faq': [
            ("Can I rotate only some pages, not all?", "Yes — select 'Specific pages', enter the page numbers or range (e.g. 1, 3-5), choose the angle, and only those pages rotate."),
            ("Does rotating a PDF change the file size?", "No — rotation is stored as a metadata flag in the PDF, not as pixel data. The file size stays virtually identical."),
            ("What angles are supported?", "90° clockwise, 180° (flip), and 90° counter-clockwise (270°)."),
        ],
        'related': [('reorder.html','move','Reorder Pages'), ('crop.html','crop','Crop PDF'), ('resize.html','maximize-2','Resize Pages'), ('merge.html','git-merge','Merge PDF')],
    },
    'watermark.html': {
        'faq': [
            ("Can I change the watermark color or opacity?", "Yes — choose any color from the picker and adjust the opacity slider before clicking Apply."),
            ("Is the watermark permanent?", "Yes — the text is drawn directly into the PDF page content and cannot be removed without specialized software."),
            ("Can I watermark only specific pages?", "Currently, the watermark is applied to all pages. For selective watermarking, split the PDF first, watermark the target pages, then merge."),
        ],
        'related': [('protect.html','lock','Password Protect'), ('sign.html','pen-tool','Sign PDF'), ('redact.html','eraser','Redact PDF'), ('remove-metadata.html','shield-off','Remove Metadata')],
    },
    'page-numbers.html': {
        'faq': [
            ("Can I start numbering from a page other than 1?", "Yes — set the starting number in the options. Useful when a document is part of a larger series."),
            ("Where are the page numbers placed?", "You can choose bottom-left, bottom-center, bottom-right, top-left, top-center, or top-right."),
            ("What fonts and colors are supported?", "Numbers are rendered in Helvetica (built into pdf-lib). You can choose black, blue, or gray."),
        ],
        'related': [('header-footer.html','layout-template','Header & Footer'), ('watermark.html','droplets','Watermark'), ('merge.html','git-merge','Merge PDF'), ('reorder.html','move','Reorder Pages')],
    },
    'crop.html': {
        'faq': [
            ("Does cropping remove the hidden content permanently?", "The crop box hides content outside the selected area, but the underlying data remains in the PDF. For true removal, consider redacting the content first."),
            ("Can I crop different areas on different pages?", "Currently, the same crop area is applied to all pages. Crop by page range is on the roadmap."),
            ("What unit is used for crop values?", "Pixels on the rendered preview. The tool converts them to PDF points (1/72 inch) automatically."),
        ],
        'related': [('rotate.html','rotate-cw','Rotate PDF'), ('resize.html','maximize-2','Resize Pages'), ('crop-margins.html','scan','Crop White Margins'), ('redact.html','eraser','Redact PDF')],
    },
    'resize.html': {
        'faq': [
            ("Can I convert a PDF to A4 format?", "Yes — select A4 from the preset list and click Resize. All pages will be scaled to fit A4 (210×297mm)."),
            ("Does resizing affect text sharpness?", "No — text and vector graphics scale perfectly. Raster images may appear slightly softer if the page is enlarged significantly."),
            ("What page sizes are available?", "A4, A3, Letter, Legal, Tabloid, and custom dimensions in mm or inches."),
        ],
        'related': [('crop.html','crop','Crop PDF'), ('rotate.html','rotate-cw','Rotate PDF'), ('compress.html','minimize-2','Compress PDF'), ('merge.html','git-merge','Merge PDF')],
    },
    'protect.html': {
        'faq': [
            ("What encryption level is used?", "AES-256 bit encryption via pdf-lib, which is the industry standard for PDF security."),
            ("Can I set separate user and owner passwords?", "Currently, one password is set for opening the document. Owner password support is planned."),
            ("Will the password work in all PDF readers?", "Yes — AES-256 encrypted PDFs are supported by Adobe Acrobat, Preview, Chrome, Edge, and all major viewers."),
        ],
        'related': [('unlock.html','lock-open','Unlock PDF'), ('sign.html','pen-tool','Sign PDF'), ('watermark.html','droplets','Watermark'), ('redact.html','eraser','Redact PDF')],
    },
    'unlock.html': {
        'faq': [
            ("Can FusionPDF crack a password I don't know?", "No — you must know the password. FusionPDF uses it to decrypt the PDF, then saves a new unprotected version."),
            ("Why does my PDF still ask for a password after unlocking?", "Some PDFs have both a user (open) password and an owner (permissions) password. The tool handles user passwords."),
            ("Is my password sent to a server?", "Never. Everything runs in your browser. Your password and your file never leave your device."),
        ],
        'related': [('protect.html','lock','Protect PDF'), ('sign.html','pen-tool','Sign PDF'), ('remove-metadata.html','shield-off','Remove Metadata'), ('repair.html','wrench','Repair PDF')],
    },
    'sign.html': {
        'faq': [
            ("Is the signature legally binding?", "A drawn or typed signature image is a visual signature. For legally binding e-signatures with cryptographic certificates, a dedicated signing service is required."),
            ("Can I reuse my signature?", "Your signature is stored locally in your browser's localStorage and reloaded automatically on your next visit."),
            ("What file format is the signature saved in?", "The signature is drawn on a canvas and embedded as a PNG image directly into the PDF page."),
        ],
        'related': [('protect.html','lock','Protect PDF'), ('watermark.html','droplets','Watermark'), ('flatten-forms.html','lock-keyhole','Flatten Form'), ('redact.html','eraser','Redact PDF')],
    },
    'word-to-pdf.html': {
        'faq': [
            ("Are fonts preserved in the conversion?", "The tool renders the DOCX content as closely as possible, but complex layouts with custom fonts may differ slightly from the Word version."),
            ("What versions of .docx are supported?", "Standard .docx files (Word 2007 and later). Legacy .doc format is not supported."),
            ("Does the conversion keep hyperlinks?", "Basic hyperlinks are preserved. Complex macros, form fields, and tracked changes are not supported."),
        ],
        'related': [('excel-to-pdf.html','table','Excel to PDF'), ('img-to-pdf.html','image','Image to PDF'), ('compress.html','minimize-2','Compress PDF'), ('merge.html','git-merge','Merge PDF')],
    },
    'excel-to-pdf.html': {
        'faq': [
            ("Are formulas recalculated during conversion?", "The tool reads the cached cell values in the .xlsx file — it does not recalculate formulas."),
            ("Are multiple sheets converted?", "Yes — each sheet becomes a separate page in the PDF."),
            ("What happens to charts and images?", "Charts and images are included in the output. Complex pivot table formatting may be simplified."),
        ],
        'related': [('word-to-pdf.html','file-text','Word to PDF'), ('img-to-pdf.html','image','Image to PDF'), ('compress.html','minimize-2','Compress PDF'), ('merge.html','git-merge','Merge PDF')],
    },
    'img-to-pdf.html': {
        'faq': [
            ("What image formats are supported?", "JPG, PNG, and WEBP. For each image, a new PDF page is created at the image's natural dimensions."),
            ("Can I combine multiple images into one PDF?", "Yes — select multiple images at once. They are inserted as separate pages in the order you selected them."),
            ("Is the image quality reduced?", "No — images are embedded at their original resolution without any re-encoding."),
        ],
        'related': [('pdf-to-img.html','image','PDF to Images'), ('scan-to-pdf.html','camera','Scan to PDF'), ('compress.html','minimize-2','Compress PDF'), ('thumbnails.html','layout-grid','PDF Thumbnails')],
    },
    'pdf-to-img.html': {
        'faq': [
            ("What format are the output images?", "Each page is exported as a PNG at the scale you choose. PNG is lossless and ideal for archiving."),
            ("Can I choose the output resolution?", "Yes — scale 1x (standard screen), 2x (retina quality), or 3x (high-resolution print)."),
            ("How do I get all pages at once?", "All pages are rendered and download automatically as individual PNG files."),
        ],
        'related': [('img-to-pdf.html','image','Image to PDF'), ('thumbnails.html','layout-grid','PDF Thumbnails'), ('extract-text.html','file-text','Extract Text'), ('compress.html','minimize-2','Compress PDF')],
    },
    'html-to-pdf.html': {
        'faq': [
            ("What HTML features are supported?", "Standard HTML5 and CSS3. JavaScript is not executed. External resources (fonts, images) may not load due to CORS restrictions."),
            ("Can I convert a live website URL?", "No — paste HTML source code directly. For full page rendering including JS, a server-side tool is needed."),
            ("Does the output match the browser view exactly?", "Very closely for static HTML. Dynamic content relying on JavaScript will not be included."),
        ],
        'related': [('word-to-pdf.html','file-text','Word to PDF'), ('img-to-pdf.html','image','Image to PDF'), ('compress.html','minimize-2','Compress PDF'), ('merge.html','git-merge','Merge PDF')],
    },
    'extract-text.html': {
        'faq': [
            ("Does it work on scanned PDFs?", "Scanned PDFs contain images, not text. Use the OCR tool instead to extract text from scanned documents."),
            ("Is the text formatting preserved?", "Plain text is extracted — paragraph breaks are kept but complex layout (columns, tables) is linearized."),
            ("What file format is the output?", "A plain .txt file containing all extracted text, one page after another."),
        ],
        'related': [('ocr.html','scan-text','OCR Extract Text'), ('remove-metadata.html','shield-off','Remove Metadata'), ('split.html','file-split','Split PDF'), ('thumbnails.html','layout-grid','PDF Thumbnails')],
    },
    'remove-metadata.html': {
        'faq': [
            ("What metadata is removed?", "Author, title, subject, keywords, creator, producer, creation date, modification date, and all custom properties."),
            ("Does removing metadata affect the PDF content?", "No — only invisible metadata fields are removed. Text, images, and layout are untouched."),
            ("Why should I remove PDF metadata?", "To protect privacy when sharing documents externally — metadata can reveal your name, software used, and editing history."),
        ],
        'related': [('protect.html','lock','Protect PDF'), ('redact.html','eraser','Redact PDF'), ('compress.html','minimize-2','Compress PDF'), ('flatten-forms.html','lock-keyhole','Flatten Form')],
    },
    'repair.html': {
        'faq': [
            ("What kind of PDF damage can be repaired?", "Truncated files, corrupted cross-reference tables, and minor structural errors. Severely corrupted files may not be recoverable."),
            ("Will repair recover deleted pages?", "No — the tool reconstructs the PDF structure from what remains. Deleted or overwritten data cannot be recovered."),
            ("My PDF still won't open after repair — what now?", "Try opening it in a different PDF viewer (Chrome, Firefox, Adobe). If it still fails, the file may be too damaged to recover."),
        ],
        'related': [('unlock.html','lock-open','Unlock PDF'), ('compress.html','minimize-2','Compress PDF'), ('remove-metadata.html','shield-off','Remove Metadata'), ('pdfa.html','archive','PDF/A')],
    },
    'reorder.html': {
        'faq': [
            ("Can I delete pages while reordering?", "Yes — click the trash icon on any page thumbnail to remove it from the output."),
            ("Is there a maximum number of pages?", "No fixed limit, but very large PDFs (500+ pages) may be slow to render thumbnails in the browser."),
            ("Can I undo a page deletion?", "Not currently — reload the page to start over if you delete a page by mistake."),
        ],
        'related': [('split.html','file-split','Split PDF'), ('merge.html','git-merge','Merge PDF'), ('delete-pages.html','trash-2','Delete Pages'), ('duplicate-pages.html','copy','Duplicate Pages')],
    },
    'reverse.html': {
        'faq': [
            ("Why would I reverse the page order of a PDF?", "Common use cases: fixing a scanner that outputs pages in reverse, creating a back-to-front print layout, or reversing a presentation order."),
            ("Does reversing change page content?", "No — only the order of pages changes. Content, formatting, and quality are preserved exactly."),
            ("Can I reverse a page range only?", "Currently, the entire document is reversed. To reverse a subset, split the target range, reverse it, then merge it back."),
        ],
        'related': [('reorder.html','move','Reorder Pages'), ('split.html','file-split','Split PDF'), ('merge.html','git-merge','Merge PDF'), ('interleave.html','shuffle','Interleave PDF')],
    },
    'interleave.html': {
        'faq': [
            ("What is interleaving used for?", "Interleaving merges two PDFs by alternating pages: page 1 from PDF A, page 1 from PDF B, page 2 from A, etc. Useful when a duplex scanner outputs odd and even pages separately."),
            ("Do the two PDFs need to have the same number of pages?", "No — if one PDF has more pages, the remaining pages are appended at the end."),
            ("Can I interleave in reverse order (even pages scanned upside down)?", "Use the Reverse tool first on the second PDF, then interleave."),
        ],
        'related': [('merge.html','git-merge','Merge PDF'), ('reverse.html','flip-horizontal','Reverse PDF'), ('reorder.html','move','Reorder Pages'), ('split.html','file-split','Split PDF')],
    },
    'delete-pages.html': {
        'faq': [
            ("Can I delete a range of pages?", "Yes — enter ranges like 2-5, 8 to delete pages 2 through 5 and page 8 in one step."),
            ("Can I preview which pages will be deleted?", "The tool shows page thumbnails — click to select/deselect pages visually before processing."),
            ("Is there an undo?", "No — the tool produces a new PDF. Your original file is untouched, so just reload to start over."),
        ],
        'related': [('split.html','file-split','Split PDF'), ('reorder.html','move','Reorder Pages'), ('duplicate-pages.html','copy','Duplicate Pages'), ('insert-blank.html','file-plus','Insert Blank Pages')],
    },
    'scan-to-pdf.html': {
        'faq': [
            ("What image formats can I use as scans?", "JPG, PNG, and WEBP. Take a photo with your phone camera and upload it directly."),
            ("How is Scan to PDF different from Image to PDF?", "Both convert images to PDF. Scan to PDF is optimized for document photos — it applies slight sharpening and embeds images at full quality for legible text."),
            ("Can I OCR the scanned PDF afterward?", "Yes — use the OCR tool on the resulting PDF to extract selectable, searchable text."),
        ],
        'related': [('ocr.html','scan-text','OCR Extract Text'), ('img-to-pdf.html','image','Image to PDF'), ('compress.html','minimize-2','Compress PDF'), ('crop-margins.html','scan','Crop White Margins')],
    },
    'header-footer.html': {
        'faq': [
            ("Can I add different headers on different pages?", "Currently, the same header/footer is applied to all pages. For different content per page, process page ranges separately."),
            ("Does the header/footer use a font I need to install?", "No — it uses Helvetica, a standard PDF font built into pdf-lib. No external fonts are required."),
            ("Can I add a page number in the header?", "Yes — use the {page} placeholder in your header/footer text and it will be replaced with the current page number."),
        ],
        'related': [('page-numbers.html','hash','Page Numbers'), ('watermark.html','droplets','Watermark'), ('merge.html','git-merge','Merge PDF'), ('booklet.html','book-open','Booklet')],
    },
    'grayscale.html': {
        'faq': [
            ("How does grayscale conversion work in the browser?", "Each page is rendered to a canvas using PDF.js, converted to grayscale pixel-by-pixel, and repackaged as a new PDF."),
            ("Will the text remain sharp after conversion?", "Yes — text is re-rendered at high resolution and remains fully legible."),
            ("What is the difference between Grayscale and Black & White?", "Grayscale preserves shades of gray (photos look natural). Black & White applies a hard threshold — everything becomes pure black or pure white."),
        ],
        'related': [('compress.html','minimize-2','Compress PDF'), ('pdfa.html','archive','PDF/A'), ('remove-metadata.html','shield-off','Remove Metadata'), ('thumbnails.html','layout-grid','PDF Thumbnails')],
    },
    'duplicate-pages.html': {
        'faq': [
            ("Where are the duplicate pages inserted?", "Immediately after the original page. So if you duplicate page 3 twice, the result is: ...p3, p3-copy1, p3-copy2, p4..."),
            ("Can I duplicate non-consecutive pages?", "Yes — click any combination of pages in the thumbnail grid before processing."),
            ("Does duplicating increase file size proportionally?", "Yes — each copy adds the same data as the original page, so duplicating all pages roughly doubles the file size."),
        ],
        'related': [('reorder.html','move','Reorder Pages'), ('insert-blank.html','file-plus','Insert Blank Pages'), ('delete-pages.html','trash-2','Delete Pages'), ('split.html','file-split','Split PDF')],
    },
    'pdfa.html': {
        'faq': [
            ("What is PDF/A and why would I need it?", "PDF/A is an ISO standard for long-term archiving. It embeds all fonts and resources so the document looks identical in 50 years. Required by many government and legal institutions."),
            ("What is the difference between PDF/A-1a and PDF/A-1b?", "FusionPDF produces PDF/A-1b, which guarantees visual appearance. PDF/A-1a additionally requires tagged structure for accessibility — that requires full re-processing on a server."),
            ("Will my existing PDF lose any content?", "Transparency effects and embedded multimedia may be flattened. Text, images, and standard vector graphics are preserved."),
        ],
        'related': [('compress.html','minimize-2','Compress PDF'), ('remove-metadata.html','shield-off','Remove Metadata'), ('protect.html','lock','Protect PDF'), ('repair.html','wrench','Repair PDF')],
    },
    'flatten-forms.html': {
        'faq': [
            ("What is flattening a PDF form?", "Flattening converts interactive form fields (text boxes, checkboxes, signatures) into static content. The values are visible but can no longer be edited."),
            ("Why flatten a form before sending?", "To prevent recipients from changing the filled-in values, and to ensure the form renders identically in all PDF viewers."),
            ("Does flattening remove the data?", "No — the data (your typed answers) is preserved, just made non-editable. Blank fields become blank areas."),
        ],
        'related': [('remove-annotations.html','message-square-x','Remove Annotations'), ('protect.html','lock','Protect PDF'), ('sign.html','pen-tool','Sign PDF'), ('redact.html','eraser','Redact PDF')],
    },
    'insert-blank.html': {
        'faq': [
            ("What size is the inserted blank page?", "The blank page matches the dimensions of the adjacent page in the PDF, so it fits consistently."),
            ("Can I insert multiple blank pages at once?", "Yes — set the count field to insert 2, 3, or more blank pages in one step."),
            ("What is this useful for?", "Adding separator pages between sections, leaving space for handwritten notes, or aligning a double-sided document for printing."),
        ],
        'related': [('delete-pages.html','trash-2','Delete Pages'), ('duplicate-pages.html','copy','Duplicate Pages'), ('reorder.html','move','Reorder Pages'), ('booklet.html','book-open','Booklet')],
    },
    'booklet.html': {
        'faq': [
            ("How does booklet imposition work?", "Pages are rearranged so that when printed double-sided and folded in half, the result reads as a booklet. For example, for an 8-page booklet: sheet 1 front shows pages 8 and 1, back shows pages 2 and 7."),
            ("Does my PDF need an even number of pages?", "No — blank pages are automatically added to reach the next multiple of 4 if needed."),
            ("How do I print the resulting PDF?", "Print double-sided (flip on short edge), then fold the sheets in half and staple in the middle."),
        ],
        'related': [('n-up.html','layout-grid','N-up PDF'), ('insert-blank.html','file-plus','Insert Blank Pages'), ('merge.html','git-merge','Merge PDF'), ('reorder.html','move','Reorder Pages')],
    },
    'n-up.html': {
        'faq': [
            ("What does N-up mean?", "N-up printing places multiple pages on a single sheet. FusionPDF does 4-up: 4 original pages arranged in a 2×2 grid on each A4 sheet."),
            ("Will the text be readable at 4-up?", "That depends on the original font size. Large-print documents work well; dense text may become too small."),
            ("What paper size is the output?", "A4 (210×297mm) with pages scaled proportionally to fit the 2×2 grid."),
        ],
        'related': [('booklet.html','book-open','Booklet Imposition'), ('resize.html','maximize-2','Resize PDF'), ('compress.html','minimize-2','Compress PDF'), ('merge.html','git-merge','Merge PDF')],
    },
    'redact.html': {
        'faq': [
            ("Is the redacted content permanently removed?", "Yes — black rectangles are drawn directly into the PDF page content using pdf-lib. The original content underneath is not recoverable from the file."),
            ("Can I redact text selectively?", "Draw a rectangle over any area — text, images, signatures, or any visual content. Precision depends on how carefully you draw."),
            ("Does redaction work on scanned PDFs?", "Yes — since redaction draws on the rendered page, it works on scanned images just as well as on text PDFs."),
        ],
        'related': [('remove-annotations.html','message-square-x','Remove Annotations'), ('protect.html','lock','Protect PDF'), ('remove-metadata.html','shield-off','Remove Metadata'), ('flatten-forms.html','lock-keyhole','Flatten Form')],
    },
    'ocr.html': {
        'faq': [
            ("Why does the first run take longer?", "Tesseract.js downloads the language model (~10 MB) on first use. Subsequent runs use the browser cache and start instantly."),
            ("Which languages are supported?", "English, French, Spanish, German, Portuguese, and more. Select the document language before running OCR for best accuracy."),
            ("Can I edit the extracted text?", "The result appears in a text area where you can edit it before copying or downloading as .txt."),
        ],
        'related': [('extract-text.html','file-text','Extract Text'), ('scan-to-pdf.html','camera','Scan to PDF'), ('thumbnails.html','layout-grid','PDF Thumbnails'), ('compress.html','minimize-2','Compress PDF')],
    },
    'thumbnails.html': {
        'faq': [
            ("What resolution are the thumbnails?", "Pages are rendered at 0.5× scale — sufficient for visual preview. Adjust the scale in the browser console if you need higher resolution output."),
            ("Can I download all thumbnails at once?", "Yes — click 'Download all as ZIP' to get every page as a PNG in a single archive."),
            ("Can I use thumbnails to check a PDF before processing?", "Absolutely — that is the most common use case. Load your PDF, scan the thumbnails, then use the right tool."),
        ],
        'related': [('pdf-to-img.html','image','PDF to Images'), ('extract-text.html','file-text','Extract Text'), ('reorder.html','move','Reorder Pages'), ('compress.html','minimize-2','Compress PDF')],
    },
    'crop-margins.html': {
        'faq': [
            ("How does automatic margin detection work?", "FusionPDF renders each page to a canvas with PDF.js, then scans pixel rows and columns to find the first and last non-white pixel. The content bounding box is used as the new crop area."),
            ("What if my pages have colored backgrounds?", "Increase the sensitivity setting. 'High' detects any pixel that is not near-white (RGB > 250). 'Low' only detects pure white margins."),
            ("Does cropping reduce the file size?", "Slightly — the MediaBox is updated but the hidden content remains in the file. For real size reduction, use the Compress tool afterward."),
        ],
        'related': [('crop.html','crop','Crop PDF'), ('scan-to-pdf.html','camera','Scan to PDF'), ('compress.html','minimize-2','Compress PDF'), ('thumbnails.html','layout-grid','PDF Thumbnails')],
    },
    'remove-annotations.html': {
        'faq': [
            ("What types of annotations are removed?", "All annotation types: text comments, sticky notes, highlights, underlines, strikethroughs, ink drawings, stamps, file attachments, and links."),
            ("Are form fields also removed?", "No — form fields are a different PDF structure. Use the Flatten Form tool to remove/lock form fields."),
            ("Is there any way to recover removed annotations?", "No — the operation is permanent. Keep a backup of your original PDF if you may need the annotations later."),
        ],
        'related': [('flatten-forms.html','lock-keyhole','Flatten Form'), ('redact.html','eraser','Redact PDF'), ('protect.html','lock','Protect PDF'), ('remove-metadata.html','shield-off','Remove Metadata')],
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# Helper: build FAQ JSON-LD
# ─────────────────────────────────────────────────────────────────────────────
def faq_jsonld(faqs):
    items = ','.join(
        f'{{"@type":"Question","name":"{q}","acceptedAnswer":{{"@type":"Answer","text":"{a}"}}}}'
        for q, a in faqs
    )
    return f'{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{items}]}}'

# ─────────────────────────────────────────────────────────────────────────────
# Helper: build related tools HTML
# ─────────────────────────────────────────────────────────────────────────────
def related_html(related):
    links = '\n      '.join(
        f'<a href="{href}" class="rel-tool"><i data-lucide="{icon}"></i><span>{label}</span></a>'
        for href, icon, label in related
    )
    return f'''
<section class="related-tools">
  <div class="related-inner">
    <h2 data-t="related_title">Related Tools</h2>
    <div class="related-grid">
      {links}
    </div>
  </div>
</section>
'''

# ─────────────────────────────────────────────────────────────────────────────
# Helper: build FAQ HTML (visible accordion)
# ─────────────────────────────────────────────────────────────────────────────
def faq_html(faqs):
    items = '\n    '.join(
        f'<details class="tseo-faq"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in faqs
    )
    return f'''    <div class="tool-seo-block">
      <h2>Frequently Asked Questions</h2>
      <div class="tseo-faqs">
    {items}
      </div>
    </div>'''

# ─────────────────────────────────────────────────────────────────────────────
# Process each tool page
# ─────────────────────────────────────────────────────────────────────────────
updated = 0
skipped = 0

for filename, data in TOOLS.items():
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        print(f'SKIP (not found): {filename}')
        skipped += 1
        continue

    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()

    changed = False

    # 1. Add FAQPage JSON-LD (after last existing ld+json script)
    if '"FAQPage"' not in html:
        faq_ld = faq_jsonld(data['faq'])
        faq_script = f'<script type="application/ld+json">{faq_ld}</script>\n'
        # Insert before </head>
        html = html.replace('</head>', faq_script + '</head>', 1)
        changed = True

    # 2. Add FAQ visible section inside tool-seo
    if 'tseo-faq' not in html and '</section>' in html:
        faq_block = faq_html(data['faq'])
        # Insert before closing </section> of tool-seo
        idx = html.rfind('</div>\n</section>')
        if idx < 0:
            idx = html.rfind('  </div>\n</section>')
        if idx >= 0:
            html = html[:idx] + '\n' + faq_block + '\n  ' + html[idx:]
            changed = True

    # 3. Add related tools section (before <footer>)
    if 'related-tools' not in html:
        rel = related_html(data['related'])
        html = html.replace('\n<footer>', rel + '\n<footer>', 1)
        changed = True

    if changed:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(html)
        updated += 1
        print(f'OK: {filename}')
    else:
        skipped += 1

print(f'\nDone: {updated} updated, {skipped} skipped.')
