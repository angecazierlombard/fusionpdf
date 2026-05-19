import re, os, json

DIR = r"c:\Documents\pdf-tools"

# Each tool: (h2_seo, intro_p1, intro_p2, [(step_name, step_desc)x3], [(q,a)x5], json_ld_type)
# json_ld_type: 'howto' | 'webapp'

TOOLS = {

'split.html': (
  "Split PDF Free Online — Extract Exact Pages",
  "FusionPDF's PDF splitter lets you extract specific pages from any PDF, or separate every page into its own file — all in your browser, with no upload and no sign-up.",
  "Whether you need to pull a single page, a range like pages 3–7, or split a 100-page document into individual PDFs, it works the same: drop your file, set your options, download.",
  [("Upload your PDF", "Drag & drop your PDF onto the tool above, or click to select it from your device."),
   ("Choose split mode", "Enter specific page numbers or ranges (e.g. 1-3, 5, 8), or choose 'Split all' to get every page as a separate PDF."),
   ("Download the result", "Click the button. Your extracted pages or split files download instantly — as a single PDF or a ZIP archive.")],
  [("Can I split a PDF for free?", "Yes — FusionPDF's PDF splitter is 100% free. No subscription, no account, no limits."),
   ("How do I extract specific pages from a PDF?", "Enter the page numbers or ranges you want (e.g. 1, 3-5, 7) in the page field, then click to extract. Only those pages will appear in the output PDF."),
   ("Does splitting a PDF reduce its quality?", "No. FusionPDF copies pages directly without re-encoding them. The output pages are identical in quality to the originals."),
   ("Can I split a PDF into individual pages?", "Yes — choose 'Split all pages' mode. Each page becomes its own PDF file, and they are bundled in a ZIP archive for download."),
   ("Are my files uploaded to a server?", "Never. All processing happens locally in your browser. Your files never leave your device.")],
  "Split PDF", "split a PDF into separate files or extract specific pages",
),

'compress.html': (
  "Compress PDF Free Online — Reduce File Size",
  "FusionPDF's PDF compressor reduces the size of your PDF by re-rendering pages at a lower quality — entirely in your browser. No server, no upload, no sign-up required.",
  "Choose from three quality presets (High, Medium, Low) or set an exact JPEG quality percentage. You get a live file size estimate before you download.",
  [("Upload your PDF", "Drop your PDF onto the tool above, or click to browse. Works with any PDF, regardless of size."),
   ("Choose quality level", "Select High (minimal compression), Medium (recommended), or Low (smallest file). Adjust the slider for precise control."),
   ("Download the compressed PDF", "Click 'Compress & Download'. Your browser processes the file and delivers the smaller PDF instantly.")],
  [("How much can FusionPDF compress a PDF?", "It depends on the content. Image-heavy PDFs can be compressed by 50–80%. Text-only PDFs will see less reduction since text is already compact."),
   ("Will compression affect text quality?", "Yes — FusionPDF works by re-rasterizing pages as JPEG images. Text may appear slightly softer at low quality settings. Use Medium or High for documents with small text."),
   ("Can I compress a PDF for free?", "Yes — 100% free, no account, no limits on file size or number of uses."),
   ("Is there a file size limit?", "No fixed limit. Very large PDFs may take longer since processing happens locally in your browser."),
   ("Are my files safe?", "Completely. FusionPDF never uploads your files. All compression happens in your browser using JavaScript.")],
  "Compress PDF", "reduce PDF file size",
),

'rotate.html': (
  "Rotate PDF Pages Free Online — Any Angle",
  "FusionPDF's PDF rotation tool lets you rotate pages by any angle — 90°, 180°, 270° for lossless rotation, or any custom angle like 45° or 64° using canvas-based rasterization.",
  "Select all pages or specific ones. Lossless rotation for 90°/180°/270° preserves full quality. Custom angles re-render pages as images.",
  [("Upload your PDF", "Drag & drop your PDF, or click to select it. Works with any PDF."),
   ("Select pages and angle", "Choose to rotate all pages or specific ones. Set the angle with the preset buttons (90°, 180°, 270°) or type any custom angle."),
   ("Download the rotated PDF", "Click 'Rotate & Download'. For standard angles, rotation is lossless. For custom angles, pages are rasterized at 150 DPI.")],
  [("Can I rotate just one page in a PDF?", "Yes — select specific pages using the page selector, then apply rotation only to those pages."),
   ("Is rotation lossless?", "Yes for 90°, 180° and 270° — those use pdf-lib to set the rotation flag directly, preserving all content. Custom angles re-render pages as images."),
   ("Can I rotate a PDF to any angle?", "Yes — type any angle from -180° to 180° in the number input, or use the slider for precise control."),
   ("Can I rotate all pages at once?", "Yes — select 'All pages' to apply the same rotation to every page in the document."),
   ("Does rotating a PDF change its file size?", "Not for 90°/180°/270° — those are lossless. Custom angles re-rasterize pages, which may increase file size slightly.")],
  "Rotate PDF", "rotate PDF pages by any angle",
),

'watermark.html': (
  "Add Watermark to PDF Free Online — Custom Text",
  "FusionPDF's watermark tool lets you stamp any text on every page of your PDF. Customize the opacity, size, angle and color — directly in your browser with no upload.",
  "Common uses include marking documents as CONFIDENTIAL, DRAFT, APPROVED, or adding your company name as a subtle overlay.",
  [("Upload your PDF", "Drop your PDF onto the tool. It opens locally — nothing is sent to a server."),
   ("Configure your watermark", "Type the watermark text, choose font size, opacity (5–80%), rotation angle and color. The settings are visual and immediate."),
   ("Download the watermarked PDF", "Click 'Add Watermark'. The watermark is embedded on every page using pdf-lib and downloads instantly.")],
  [("Can I add a watermark to a PDF for free?", "Yes — completely free. No account, no file size limit, no limit on uses."),
   ("Can I choose a custom watermark color?", "Yes — use the color picker to choose any color, or click one of the quick presets (Gray, Red, Blue, Black)."),
   ("Can I control watermark transparency?", "Yes — the opacity slider goes from 5% (nearly invisible) to 80% (quite strong). 30% is a good starting point."),
   ("Can I set a custom watermark angle?", "Yes — use the slider (-180° to +180°) or type any angle. Presets for 45°, 0° and -45° are provided."),
   ("Is the watermark permanent?", "The watermark is embedded in the PDF using pdf-lib. It can be removed by someone with the right tools — for permanent protection, use a rasterized approach.")],
  "Add Watermark to PDF", "add a text watermark to every page of a PDF",
),

'page-numbers.html': (
  "Add Page Numbers to PDF Free Online",
  "FusionPDF's page numbering tool lets you add page numbers to any PDF — choose position (bottom center, top right, etc.), font size, color and custom format.",
  "Supports simple formats like '1', '1 / 10', or fully custom templates using {n} for current page and {total} for total pages.",
  [("Upload your PDF", "Drop your PDF or click to browse. It stays on your device throughout."),
   ("Configure page numbers", "Choose position, font size, color and format. Use {n} for page number and {total} for total pages in custom format mode."),
   ("Download the numbered PDF", "Click 'Add page numbers'. The numbers are embedded using pdf-lib and the file downloads immediately.")],
  [("Can I add page numbers to a PDF for free?", "Yes — completely free. No account, no limits."),
   ("Can I choose where page numbers appear?", "Yes — choose from 6 positions: bottom left, center or right, and top left, center or right."),
   ("Can I use a custom page number format?", "Yes — switch to 'Custom' format and type any template. Use {n} for the current page and {total} for the total page count. Example: 'Page {n} of {total}'."),
   ("What font size can I use for page numbers?", "You can set any size from 8pt to 32pt using the font size control."),
   ("Can I change the page number color?", "Yes — use the color picker or quick presets (black, gray, blue, red) to set any color.")],
  "Add Page Numbers to PDF", "add page numbers to a PDF",
),

'crop.html': (
  "Crop PDF Pages Free — Remove Margins Online",
  "FusionPDF's crop tool lets you trim the margins of PDF pages — remove white borders, resize the visible area, or adjust the page box. No upload, no sign-up, 100% free.",
  "Useful for cleaning up scanned documents, removing unwanted headers/footers, or preparing PDFs for printing on different paper sizes.",
  [("Upload your PDF", "Drop your PDF or click to browse. Processing happens entirely in your browser."),
   ("Set crop margins", "Enter the amount to crop from each side (top, bottom, left, right) in points or millimeters."),
   ("Download the cropped PDF", "Click 'Crop & Download'. The crop box is adjusted in the PDF metadata by pdf-lib — no re-rendering, lossless.")],
  [("Does cropping a PDF change quality?", "No — FusionPDF adjusts the PDF's crop box without re-rendering content. It's a lossless operation."),
   ("Can I crop individual pages differently?", "Currently, the same crop is applied to all pages. Per-page cropping is on the roadmap."),
   ("Can I remove white margins from a scanned PDF?", "Yes — crop equal amounts from each side to remove typical scan borders."),
   ("Is there a file size limit?", "No fixed limit. All processing happens locally in your browser."),
   ("Will cropping permanently remove content?", "No — cropping adjusts the crop box, which hides content outside the visible area but does not delete it. The content can be restored by re-setting the crop box.")],
  "Crop PDF", "crop PDF pages and remove white margins",
),

'resize.html': (
  "Resize PDF Pages Free — A4, Letter, Custom Size",
  "FusionPDF's PDF resizer lets you change the page format of your PDF — convert to A4, A3, Letter, Legal, or any custom dimensions in millimeters.",
  "Choose portrait or landscape orientation. Page content is scaled to fit the new format while preserving aspect ratio.",
  [("Upload your PDF", "Drop your PDF or click to select. All processing stays local."),
   ("Choose the target size", "Select A4, Letter, A3, Legal or 'Custom' to enter your own width and height in millimeters."),
   ("Download the resized PDF", "Click 'Resize & Download'. Pages are rescaled and the file downloads immediately.")],
  [("Can I resize a PDF to A4 for free?", "Yes — select A4 from the format presets and click resize. Completely free, no account needed."),
   ("Can I set custom PDF page dimensions?", "Yes — choose 'Custom' and enter any width and height in millimeters."),
   ("Does resizing affect content quality?", "FusionPDF rescales the page content to fit the new format. For lossless results, try to keep aspect ratio similar. Significant ratio changes may distort content."),
   ("Can I resize all pages at once?", "Yes — the chosen format is applied to every page in the PDF."),
   ("What paper formats are supported?", "A4, A3, Letter, Legal and custom dimensions are supported.")],
  "Resize PDF", "resize PDF pages to any format",
),

'protect.html': (
  "Password Protect PDF Free Online",
  "FusionPDF's PDF protector adds an open password to your PDF, requiring viewers to enter it before the document can be opened. Everything runs in your browser — the file is never uploaded.",
  "Note: FusionPDF uses pdf-lib for encryption, which implements AES-128 protection. This is suitable for most use cases but not certified for government-level security requirements.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device — not sent anywhere."),
   ("Enter a password", "Type the password you want to set. Anyone who receives the PDF will need this password to open it."),
   ("Download the protected PDF", "Click 'Protect & Download'. The encrypted PDF is generated in your browser and downloads instantly.")],
  [("Can I add a password to a PDF for free?", "Yes — 100% free. No account, no upload, no limits."),
   ("Is the encryption secure?", "FusionPDF uses AES-128 encryption via pdf-lib. This is secure for most personal and business documents. For sensitive government or legal documents, use dedicated encryption software."),
   ("Will the password be stored anywhere?", "No. The password is only used locally in your browser to encrypt the file. It is never transmitted to any server."),
   ("Can I remove the password later?", "Yes — use FusionPDF's <a href='unlock.html'>PDF unlock tool</a> to remove the password from a protected PDF."),
   ("What happens if someone forgets the password?", "There is no recovery mechanism — keep your password safe. If you forget it, you may be locked out of the document.")],
  "Password Protect PDF", "add a password to a PDF file",
),

'unlock.html': (
  "Unlock PDF Free — Remove PDF Password Online",
  "FusionPDF's PDF unlocker removes the password from a protected PDF so you can open, edit and share it freely. All processing happens in your browser — nothing is uploaded.",
  "This tool works on PDFs where you know the password (owner or user password). It cannot bypass passwords without knowing them.",
  [("Upload your protected PDF", "Drop your password-protected PDF or browse to select it."),
   ("Enter the password", "Type the current password. FusionPDF uses it locally to decrypt the file — it is never sent anywhere."),
   ("Download the unlocked PDF", "Click 'Unlock & Download'. The decrypted PDF — with no password — downloads immediately.")],
  [("Can I remove a PDF password for free?", "Yes — completely free. No account or sign-up required."),
   ("Do I need to know the current password?", "Yes — this tool removes a known password. It cannot crack or bypass passwords without knowing them."),
   ("Is my password sent to a server?", "Never. The password is only used in your browser to decrypt the file locally. Nothing is transmitted."),
   ("What if the PDF has a permissions password only?", "Some PDFs have only an owner/permissions password (restricting printing or editing) but no open password. FusionPDF can often remove these restrictions automatically."),
   ("What is the difference between user and owner passwords?", "A user password prevents opening the document. An owner password restricts editing/printing but allows opening. FusionPDF handles both.")],
  "Unlock PDF", "remove the password from a protected PDF",
),

'sign.html': (
  "Sign PDF Online Free — Add Your Signature",
  "FusionPDF's PDF signing tool lets you draw, type or upload a signature and place it anywhere on your PDF pages — entirely in your browser, with no upload and no account.",
  "The signature is embedded as an image on the PDF page. This is an image-based signature overlay, not a cryptographic digital signature.",
  [("Upload your PDF", "Drop your PDF or browse. It never leaves your device."),
   ("Create your signature", "Draw your signature with your mouse or finger, type it, or upload an image of your signature."),
   ("Place and download", "Drag the signature to the right position on the page, resize if needed, and click 'Apply & Download'.")],
  [("Is the electronic signature legally valid?", "FusionPDF creates an image-based signature overlay. Legal validity depends on your jurisdiction and context. For legally binding e-signatures, use certified services like DocuSign or Adobe Sign."),
   ("Can I sign multiple pages?", "Yes — you can place your signature on any or all pages of the PDF."),
   ("Can I upload an image of my signature?", "Yes — switch to 'Upload' mode and select a PNG or JPG image of your signature. Transparent PNGs work best."),
   ("Does the signature change the PDF content?", "The signature is added as an image layer on top of existing content. The original text and images are preserved underneath."),
   ("Is my signature stored anywhere?", "No. Your signature drawing or image is only used locally in your browser and is discarded when you close the tab.")],
  "Sign PDF", "add a signature to a PDF document",
),

'word-to-pdf.html': (
  "Word to PDF Free — Convert DOCX Online",
  "FusionPDF converts your Word .docx files to PDF entirely in your browser using Mammoth.js for parsing and html2canvas + jsPDF for rendering. No upload, no account, free.",
  "Note: Word-to-PDF conversion in a browser is inherently limited compared to desktop tools. Complex formatting, fonts and tables may not render perfectly — this is a best-effort conversion.",
  [("Upload your Word file", "Drop your .docx file or browse to select it. Only .docx format is supported (not .doc)."),
   ("Choose options", "Select page size (A4, Letter, A3) and orientation (Portrait or Landscape). Preview the document content before converting."),
   ("Download the PDF", "Click 'Convert to PDF'. The file is rendered in your browser and the PDF downloads instantly.")],
  [("Can I convert Word to PDF for free?", "Yes — completely free. No account, no installation, no limits."),
   ("Does it support .doc files?", "No — only .docx (the modern Word format introduced in 2007). Convert .doc to .docx in Word first if needed."),
   ("Will my formatting be preserved?", "Basic formatting (paragraphs, headings, bold, italic, tables) is preserved. Complex layouts, embedded fonts, and advanced Word features may not render perfectly."),
   ("Is my Word document uploaded to a server?", "Never. FusionPDF uses Mammoth.js to parse the .docx file locally in your browser. No data is transmitted."),
   ("What is the maximum file size?", "No fixed limit, but very large or complex Word files may be slow since rendering uses html2canvas, which paints the page as a bitmap.")],
  "Word to PDF", "convert a Word .docx file to PDF",
),

'excel-to-pdf.html': (
  "Excel to PDF Free — Convert XLSX Online",
  "FusionPDF converts Excel .xlsx spreadsheets to PDF directly in your browser using SheetJS for parsing and jsPDF for output. No upload, no account, completely free.",
  "Each worksheet is rendered as a table in the PDF. Complex Excel formatting, charts and macros are not supported — this is a data-focused conversion.",
  [("Upload your Excel file", "Drop your .xlsx file or browse to select it."),
   ("Choose options", "Select page orientation (Portrait or Landscape) and paper size. Landscape works best for wide spreadsheets."),
   ("Download the PDF", "Click 'Convert to PDF'. Each sheet becomes a page in the PDF, which downloads immediately.")],
  [("Can I convert Excel to PDF for free?", "Yes — 100% free, no account, no limits on file size or uses."),
   ("Are charts converted too?", "Charts are not currently supported — only tabular data is rendered. Chart support is on the roadmap."),
   ("Does it support multiple sheets?", "Yes — each worksheet in the workbook is rendered as a separate page in the PDF."),
   ("Is my spreadsheet uploaded to a server?", "Never. SheetJS parses the file locally in your browser. No data leaves your device."),
   ("What's the best orientation for wide spreadsheets?", "Use Landscape orientation for spreadsheets with many columns. You can also adjust column widths in Excel before converting.")],
  "Excel to PDF", "convert an Excel .xlsx spreadsheet to PDF",
),

'img-to-pdf.html': (
  "Image to PDF Free — JPG, PNG to PDF Online",
  "FusionPDF's image-to-PDF tool converts JPG, PNG and WebP images into a PDF document — instantly, in your browser. Add multiple images, reorder them, choose page size and JPEG quality.",
  "Each image becomes one page in the PDF. You control the page format, orientation and quality — then download in seconds.",
  [("Upload your images", "Drop one or more JPG, PNG or WebP images. You can add multiple files and reorder them with drag and drop."),
   ("Configure options", "Choose page size (A4, Letter, etc.), orientation, fit mode (fill, fit, stretch) and JPEG quality (50–100%)."),
   ("Download the PDF", "Click 'Create PDF'. All images are combined in your browser and the PDF downloads immediately.")],
  [("Can I convert JPG to PDF for free?", "Yes — completely free, no account, no file size limit."),
   ("Can I add multiple images to one PDF?", "Yes — drop multiple images at once or add them one by one. Reorder them with drag and drop before converting."),
   ("What image formats are supported?", "JPG/JPEG, PNG and WebP are supported. GIF and TIFF are not currently supported."),
   ("Will image quality be reduced?", "Images are embedded as JPEG in the PDF. The quality slider (50–100%) controls compression. At 95% or above, quality is nearly indistinguishable from the original."),
   ("Is there a limit on the number of images?", "No limit. Add as many images as you need in one PDF.")],
  "Image to PDF", "convert images to PDF",
),

'pdf-to-img.html': (
  "PDF to Image Free — Convert PDF Pages to JPG/PNG",
  "FusionPDF's PDF-to-image converter exports every page of your PDF as a high-resolution image — PNG or JPG — at your chosen DPI (72 to 600). All done in your browser.",
  "Ideal for extracting page thumbnails, creating preview images, or converting PDF slides to image files for presentations.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device."),
   ("Choose DPI and format", "Set the resolution (72 DPI for web, 150 for standard quality, 300 for print quality). Choose PNG or JPG output."),
   ("Download images", "Click 'Convert'. Each page is rendered as a separate image and bundled in a ZIP archive for download.")],
  [("Can I convert PDF to JPG for free?", "Yes — 100% free, no account, no file size limit."),
   ("What resolution (DPI) should I choose?", "72 DPI for web thumbnails, 150 DPI for general use, 300 DPI for printing, 600 DPI for high-detail reproduction."),
   ("Are all pages converted?", "Yes — every page in the PDF becomes a separate image file, bundled in a ZIP archive."),
   ("What is the difference between PNG and JPG output?", "PNG is lossless and best for screenshots, diagrams and text. JPG is compressed and best for photos and reducing file size."),
   ("Is my PDF uploaded anywhere?", "Never. PDF.js renders the pages locally in your browser. No file leaves your device.")],
  "PDF to Image", "convert PDF pages to images",
),

'html-to-pdf.html': (
  "HTML to PDF Free — Convert Webpage Code Online",
  "FusionPDF's HTML-to-PDF tool converts raw HTML code into a PDF document in your browser. Paste your HTML, preview it, and download the PDF — no server, no account.",
  "Supports inline styles and most HTML tags. External stylesheets and JavaScript are not executed. Best for simple HTML snippets, email templates or reports.",
  [("Paste your HTML", "Enter your HTML code in the editor above. A preview renders in real time."),
   ("Set options", "Choose page size, orientation and margin. The preview updates as you type."),
   ("Download the PDF", "Click 'Convert to PDF'. html2canvas renders your HTML as a bitmap and jsPDF packages it as a PDF.")],
  [("Can I convert HTML to PDF for free?", "Yes — completely free, no account required."),
   ("Do external CSS files and JavaScript work?", "No — only inline styles are applied. External stylesheets and scripts are not loaded due to browser security restrictions."),
   ("Can I convert a full webpage to PDF?", "Not directly — paste the page's HTML source code. Note that external resources (images, fonts, CSS) may not load."),
   ("What HTML tags are supported?", "Most standard HTML tags are supported: paragraphs, headings, lists, tables, images (inline or data URIs), bold, italic and more."),
   ("Is there a character limit?", "No fixed limit, but very large HTML documents may be slow to render since html2canvas renders the entire layout as an image.")],
  "HTML to PDF", "convert HTML code to a PDF document",
),

'extract-text.html': (
  "Extract Text from PDF Free Online",
  "FusionPDF's text extractor pulls all the text content from a PDF and exports it as a plain .txt file — instantly, in your browser, with no upload.",
  "Works on PDFs that contain selectable text. Scanned PDFs (images) require OCR and are not supported by this tool.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device."),
   ("Extract text", "Click 'Extract Text'. PDF.js reads the text layer from each page and combines it."),
   ("Download the .txt file", "The extracted text downloads as a plain text file named after your original PDF.")],
  [("Can I extract text from a PDF for free?", "Yes — 100% free, no account, no file size limit."),
   ("Does it work on scanned PDFs?", "No — scanned PDFs contain images, not text. Use an OCR tool to first convert the scan to selectable text."),
   ("Is formatting preserved in the extracted text?", "Basic layout is approximated, but complex formatting (tables, columns, headers) may not be perfectly preserved in plain text."),
   ("Can I extract text from specific pages only?", "Currently, text is extracted from all pages. Page selection is on the roadmap."),
   ("Is my PDF content sent to a server?", "Never. PDF.js reads the text layer locally in your browser. No data leaves your device.")],
  "Extract Text from PDF", "extract text content from a PDF",
),

'remove-metadata.html': (
  "Remove PDF Metadata Free — Erase Author & Info",
  "FusionPDF's metadata remover clears all metadata from your PDF — author name, creation date, modification date, software used, and more. Your file, anonymized, in seconds.",
  "Useful for protecting your privacy before sharing documents publicly, submitting files for review, or distributing PDFs without exposing internal information.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device — not uploaded anywhere."),
   ("Remove metadata", "Click 'Remove Metadata'. FusionPDF uses pdf-lib to strip all metadata fields from the document."),
   ("Download the clean PDF", "The metadata-free PDF downloads immediately. The content of the document is unchanged.")],
  [("What metadata is removed?", "Author, title, subject, keywords, creator, producer, creation date and modification date are all cleared."),
   ("Can I check what metadata my PDF contains before removing it?", "The tool shows a summary of detected metadata before you process the file."),
   ("Does removing metadata affect the PDF content?", "No — only the metadata properties are cleared. All pages, text and images remain exactly as they were."),
   ("Can I remove metadata for free?", "Yes — completely free. No account, no upload, no limits."),
   ("Is my file content seen by anyone?", "No. Everything runs locally in your browser. No file or metadata is transmitted to any server.")],
  "Remove PDF Metadata", "remove metadata from a PDF",
),

'repair.html': (
  "Repair PDF Free Online — Fix Corrupted Files",
  "FusionPDF's PDF repair tool attempts to recover a damaged or corrupted PDF by reloading it with pdf-lib's error-tolerant parser. Not all PDFs can be repaired — but it's worth trying.",
  "Common causes of corruption: incomplete downloads, storage errors, transmission issues. FusionPDF can often recover content from partially damaged files.",
  [("Upload the corrupted PDF", "Drop your damaged PDF. FusionPDF will try to load it even if it triggers errors in other viewers."),
   ("Attempt repair", "Click 'Repair'. pdf-lib attempts to parse the document, rebuild the structure and save a clean copy."),
   ("Download the repaired PDF", "If repair is successful, the clean PDF downloads. If not, an error message is shown.")],
  [("Can FusionPDF repair any corrupted PDF?", "Not guaranteed. The success depends on how severely the file is damaged. FusionPDF can fix minor corruption — severely damaged files may be unrecoverable."),
   ("What types of corruption can be fixed?", "Missing cross-reference tables, truncated files, and structural errors are the most commonly fixed issues."),
   ("Is my PDF uploaded to repair it?", "No — repair is attempted locally in your browser using pdf-lib. No file is sent to a server."),
   ("What if the repair fails?", "Try other recovery tools or check if you have a backup copy of the file. Some file-hosting services keep version history."),
   ("Can I repair a password-protected PDF?", "No — you must first unlock the PDF with FusionPDF's <a href='unlock.html'>unlock tool</a>, then try to repair it.")],
  "Repair PDF", "repair a corrupted or damaged PDF file",
),

'reorder.html': (
  "Reorder PDF Pages Free — Drag & Drop Online",
  "FusionPDF's page reorder tool displays thumbnail previews of all your PDF pages. Drag and drop to rearrange them in any order, then download the reordered PDF — no upload, no sign-up.",
  "Also lets you delete individual pages during reordering. Perfect for reorganizing reports, presentations or multi-chapter documents.",
  [("Upload your PDF", "Drop your PDF or browse. Page thumbnails load automatically."),
   ("Drag pages to reorder", "Drag the thumbnails to rearrange pages in any order. Click the X on a thumbnail to delete a page."),
   ("Download the reordered PDF", "Click 'Save New Order'. pdf-lib assembles the pages in the new order and the file downloads.")],
  [("Can I reorder PDF pages for free?", "Yes — completely free. No account, no limits."),
   ("Can I also delete pages while reordering?", "Yes — click the X button on any thumbnail to remove that page from the output."),
   ("How many pages can I reorder?", "No limit. Thumbnails are rendered using PDF.js for any page count."),
   ("Does reordering affect page quality?", "No — pages are copied without re-encoding, preserving original quality."),
   ("Can I undo a reorder?", "Changes are not finalized until you click 'Save New Order'. You can rearrange thumbnails freely before downloading.")],
  "Reorder PDF Pages", "reorder pages in a PDF by drag and drop",
),

'reverse.html': (
  "Reverse PDF Page Order Free Online",
  "FusionPDF's page reversal tool flips the order of all pages in your PDF — the last page becomes first, and so on. One click, instant download, no upload.",
  "Useful for fixing double-sided scans, reversing presentation decks, or any situation where you need the pages in opposite order.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device throughout."),
   ("Reverse the order", "Click 'Reverse Pages'. FusionPDF re-assembles the PDF with pages in reverse order using pdf-lib."),
   ("Download the result", "The reversed PDF downloads immediately. The original file is unchanged.")],
  [("Can I reverse a PDF for free?", "Yes — 100% free. No account, no limits."),
   ("Does reversing affect page quality?", "No — pages are copied without re-rendering, preserving original quality."),
   ("Can I reverse just a range of pages?", "Currently, the entire document is reversed. Partial reversal is on the roadmap."),
   ("What is a common use case for reversing a PDF?", "Double-sided scanning often produces pages in the wrong order. Reversing one side before interleaving gives you the correct reading order."),
   ("Is my file uploaded to a server?", "Never. All processing uses pdf-lib locally in your browser.")],
  "Reverse PDF Pages", "reverse the page order of a PDF",
),

'interleave.html': (
  "Interleave PDF Pages Free — Merge Alternating Pages",
  "FusionPDF's interleave tool merges two PDFs by alternating their pages — page 1 from file A, page 1 from file B, page 2 from A, page 2 from B, and so on.",
  "Essential for double-sided scanning workflows: scan all fronts, scan all backs (reversed), then interleave to get the correct reading order.",
  [("Upload two PDFs", "Drop or select your two PDF files. The order matters — the first file provides odd-numbered pages in the output."),
   ("Set interleave options", "Choose whether to interleave evenly, or specify a custom ratio."),
   ("Download the result", "Click 'Interleave & Download'. The merged PDF alternates pages from both documents.")],
  [("What is PDF interleaving?", "Interleaving merges two PDFs by alternating their pages: A1, B1, A2, B2, A3, B3… It's the opposite of splitting a PDF into odd/even pages."),
   ("Why is interleaving used?", "The most common use case is reassembling double-sided scanned documents: scan fronts → PDF A, scan backs reversed → PDF B, interleave → final document."),
   ("What if the two PDFs have different page counts?", "The remaining pages from the longer PDF are appended at the end after interleaving is complete."),
   ("Can I interleave PDFs for free?", "Yes — 100% free, no account required."),
   ("Is my file uploaded?", "No — interleaving is done locally using pdf-lib. Your files never leave your browser.")],
  "Interleave PDF Pages", "merge two PDFs by alternating their pages",
),

'delete-pages.html': (
  "Delete PDF Pages Free Online",
  "FusionPDF's page deletion tool shows thumbnails of all your PDF pages. Click to select the ones you want to remove, then download the PDF without those pages.",
  "Works directly in your browser — no upload, no sign-up, and the result downloads in seconds.",
  [("Upload your PDF", "Drop your PDF or browse. Page thumbnails are rendered automatically using PDF.js."),
   ("Click pages to delete", "Click any thumbnail to mark it for deletion (it dims with an X). Click again to unmark it."),
   ("Download the trimmed PDF", "Click 'Delete & Download'. pdf-lib creates the output PDF without the selected pages.")],
  [("Can I delete PDF pages for free?", "Yes — completely free. No account, no limits."),
   ("Can I delete multiple pages at once?", "Yes — click as many pages as you want to mark for deletion, then delete them all in one operation."),
   ("Can I preview pages before deleting?", "Yes — PDF.js renders thumbnails for every page so you can see exactly which pages you're removing."),
   ("Does deleting pages affect quality?", "No — remaining pages are copied without re-rendering, preserving original quality."),
   ("Can I undo a deletion?", "Not after downloading. However, your original file is untouched — the deletion only applies to the output PDF.")],
  "Delete PDF Pages", "delete specific pages from a PDF",
),

'scan-to-pdf.html': (
  "Scan to PDF Free — Use Your Camera Online",
  "FusionPDF's scan-to-PDF tool uses your device's camera to capture documents and convert them to PDF — no scanner, no app, no upload required. Works on any device with a camera.",
  "Ideal for quickly digitizing paper documents, receipts, forms or notes using your smartphone, tablet or computer webcam.",
  [("Open your camera", "Click 'Start Camera' and grant camera permission when prompted."),
   ("Capture your document", "Position the document in view and click 'Capture'. Repeat for multiple pages."),
   ("Download the PDF", "Click 'Create PDF'. All captured images are assembled into a single PDF and downloaded.")],
  [("Can I scan documents to PDF for free?", "Yes — completely free. No account, no app download required."),
   ("Do I need a physical scanner?", "No — any device with a camera works: smartphone, tablet or computer webcam."),
   ("Can I scan multiple pages into one PDF?", "Yes — capture as many pages as you need. All captures are assembled into a single multi-page PDF."),
   ("What image quality does the scan produce?", "Quality depends on your camera. The tool captures at your camera's full resolution."),
   ("Is the camera feed sent to a server?", "No — camera access is local to your browser. No images are transmitted.")],
  "Scan to PDF", "scan documents to PDF using a camera",
),

'header-footer.html': (
  "Add Header & Footer to PDF Free Online",
  "FusionPDF's header and footer tool adds custom text to the top and bottom of every PDF page. Choose position, font size, and color — all in your browser, no upload needed.",
  "Common uses: adding document titles, author names, dates, confidentiality notices or page numbers to professional documents.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device throughout."),
   ("Configure header and footer", "Enter text for the header, footer or both. Choose left, center or right alignment, font size and color."),
   ("Download the result", "Click 'Add Header/Footer'. The text is added to every page using pdf-lib and the file downloads.")],
  [("Can I add a header and footer to a PDF for free?", "Yes — 100% free, no account, no file size limit."),
   ("Can I add text to only the header or only the footer?", "Yes — you can fill in one field and leave the other blank."),
   ("Can I choose the text alignment?", "Yes — left, center and right alignment are supported for both header and footer."),
   ("What fonts are available?", "Standard PDF fonts (Helvetica, Times Roman, Courier) are available. Custom fonts are not currently supported."),
   ("Is the header/footer text permanent?", "Yes — it is embedded in the PDF using pdf-lib. It can only be removed by editing the PDF with specialized software.")],
  "Add Header & Footer to PDF", "add custom text headers and footers to a PDF",
),

'grayscale.html': (
  "PDF to Grayscale Free Online — Save Printing Ink",
  "FusionPDF's grayscale converter converts every page of your PDF to grayscale or pure black & white — reducing ink usage when printing. All done in your browser, no upload.",
  "Choose between Grayscale (realistic shades of gray) or Black & White pure (high-contrast binary, useful for text-heavy documents).",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device."),
   ("Choose mode and quality", "Select Grayscale or Black & White pure. Set the DPI (72–300) to control output resolution."),
   ("Download the result", "Click 'Convert'. PDF.js renders each page, applies grayscale conversion, and pdf-lib packages the result.")],
  [("Can I convert a PDF to grayscale for free?", "Yes — completely free, no account, no file size limit."),
   ("What is the difference between Grayscale and Black & White pure?", "Grayscale preserves all shades of gray — good for photos and diagrams. Black & White pure (threshold at 128) is high-contrast and ideal for text documents."),
   ("Will converting to grayscale save ink when printing?", "Yes — color ink cartridges are not used for grayscale content. Savings depend on your printer model."),
   ("Does the conversion change file size?", "Yes — grayscale PDFs are typically smaller than color originals since pages are re-rendered as JPEG images."),
   ("What DPI should I choose?", "150 DPI is good for most uses. Use 300 DPI for high-quality printing.")],
  "PDF to Grayscale", "convert a PDF to grayscale",
),

'duplicate-pages.html': (
  "Duplicate PDF Pages Free Online",
  "FusionPDF's page duplication tool lets you select specific pages and insert copies right after the originals — choose how many copies of each page you want. No upload, no sign-up.",
  "Useful for creating templates, generating multiple copies of a form page, or building repeating document structures.",
  [("Upload your PDF", "Drop your PDF or browse. Thumbnails of all pages load automatically."),
   ("Select pages to duplicate", "Click page thumbnails to select them. Set the number of copies (1–20). A badge shows how many copies will be inserted."),
   ("Download the result", "Click 'Duplicate & Download'. Each selected page is followed immediately by its copies in the output PDF.")],
  [("Can I duplicate PDF pages for free?", "Yes — 100% free, no account, no limits."),
   ("How many copies of a page can I create?", "You can create up to 20 copies of each selected page in a single operation."),
   ("Can I duplicate multiple pages at once?", "Yes — select any number of pages and all of them will be duplicated with the same number of copies."),
   ("Where are the copies inserted?", "Each copy is inserted immediately after its original page. For example, if page 3 is duplicated twice, the output will be: …page 2, page 3, page 3 copy 1, page 3 copy 2, page 4…"),
   ("Does duplication affect page quality?", "No — pages are copied without re-encoding using pdf-lib, preserving original quality.")],
  "Duplicate PDF Pages", "duplicate specific pages in a PDF",
),

'pdfa.html': (
  "Convert PDF to PDF/A Free Online — Long-Term Archiving",
  "FusionPDF's PDF/A converter transforms your PDF to the PDF/A-1b format — an ISO standard designed for long-term document preservation. All processing is done locally.",
  "PDF/A ensures documents remain readable for decades by embedding all fonts and resources, and eliminating features that depend on external software.",
  [("Upload your PDF", "Drop your PDF or browse. It stays on your device throughout."),
   ("Choose quality setting", "Select Low, Medium or High rendering quality. Higher quality means larger file size."),
   ("Download the PDF/A file", "Click 'Convert to PDF/A'. Each page is rasterized to ensure compliance, then assembled with pdf-lib.")],
  [("What is PDF/A?", "PDF/A is an ISO standard (ISO 19005) for PDF documents intended for long-term archiving. PDF/A-1b (the version FusionPDF produces) requires all content to be self-contained."),
   ("Who needs PDF/A?", "Government agencies, legal firms, healthcare providers and archives typically require PDF/A for regulatory compliance."),
   ("Why is rasterization used?", "Rasterizing pages guarantees compliance by converting all content to images, eliminating dependencies on external fonts or resources."),
   ("Will the text be searchable in the output?", "No — rasterization converts text to images. If searchable text is required, use a certified PDF/A converter with proper font embedding."),
   ("Can I convert a PDF to PDF/A for free?", "Yes — completely free, no account, no file size limit.")],
  "Convert PDF to PDF/A", "convert a PDF to PDF/A format for archiving",
),

}

# ── Helpers ──────────────────────────────────────────────────────────────────

def build_howto_ld(tool_name, description, steps, page_url):
    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": f"How to {description}",
        "description": f"Free online tool to {description} — no sign-up required.",
        "totalTime": "PT1M",
        "tool": {"@type": "HowToTool", "name": f"FusionPDF — {tool_name}", "url": page_url},
        "step": [
            {"@type": "HowToStep", "position": i+1, "name": s[0], "text": s[1]}
            for i, s in enumerate(steps)
        ]
    }

def build_faqpage_ld(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}}
            for q, a in faqs
        ]
    }

def build_webapp_ld(tool_name, description, page_url):
    return {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": f"FusionPDF — {tool_name}",
        "url": page_url,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Any — web browser required",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "description": f"{tool_name} online. Free, no sign-up required. {description}"
    }

def build_content_section(h2, intro_p1, intro_p2, steps, faqs, tool_name, description):
    steps_html = '\n'.join(
        f'''        <div class="tseo-step">
          <div class="tseo-num">{i+1}</div>
          <div><strong>{s[0]}</strong><p>{s[1]}</p></div>
        </div>'''
        for i, s in enumerate(steps)
    )
    faqs_html = '\n'.join(
        f'''        <details class="tseo-faq">
          <summary>{q}</summary>
          <p>{a}</p>
        </details>'''
        for q, a in faqs
    )
    return f'''
<section class="tool-seo">
  <div class="tool-seo-inner">

    <div class="tool-seo-block">
      <h2>{h2}</h2>
      <p>{intro_p1}</p>
      <p>{intro_p2}</p>
    </div>

    <div class="tool-seo-block">
      <h2>How to {description} in 3 Steps</h2>
      <div class="tseo-steps">
{steps_html}
      </div>
    </div>

    <div class="tool-seo-block">
      <h2>Why Use FusionPDF?</h2>
      <ul>
        <li><strong>100% free</strong> — no subscription, no account, no hidden fees</li>
        <li><strong>No upload</strong> — all processing runs locally in your browser</li>
        <li><strong>100% private</strong> — your files never leave your device</li>
        <li><strong>No file size limit</strong> — works with any PDF size</li>
        <li><strong>Works everywhere</strong> — desktop, tablet and mobile, any modern browser</li>
      </ul>
    </div>

    <div class="tool-seo-block">
      <h2>Frequently Asked Questions</h2>
      <div class="tseo-faqs">
{faqs_html}
      </div>
    </div>

  </div>
</section>
'''

# ── Process files ─────────────────────────────────────────────────────────────

for filename, data in TOOLS.items():
    h2, p1, p2, steps, faqs, tool_name, description = data
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        print(f'SKIP {filename}')
        continue

    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    page_url = f'https://fusionpdf.pro/{filename}'

    # 1. Build JSON-LD (inject in <head> before </head>)
    ld_howto = build_howto_ld(tool_name, description, steps, page_url)
    ld_faq   = build_faqpage_ld(faqs)
    ld_app   = build_webapp_ld(tool_name, description, page_url)
    ld_block = (
        '<script type="application/ld+json">\n'
        + json.dumps([ld_app, ld_howto, ld_faq], ensure_ascii=False, indent=2)
        + '\n</script>'
    )

    # Remove existing ld+json if any
    content = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', '', content, flags=re.DOTALL)

    # Insert before </head>
    content = content.replace('</head>', ld_block + '\n</head>', 1)

    # 2. Build content section HTML
    section_html = build_content_section(h2, p1, p2, steps, faqs, tool_name, description)

    # Remove existing tool-seo section if present
    content = re.sub(r'\n?<section class="tool-seo">.*?</section>', '', content, flags=re.DOTALL)

    # Insert before <script src="js/lang.js">
    lang_tag = '<script src="js/lang.js">'
    if lang_tag in content:
        content = content.replace(lang_tag, section_html + lang_tag, 1)
    else:
        # fallback: insert before first <script src>
        content = re.sub(r'(<script src=")', section_html + r'\1', content, count=1)

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'OK  {filename}')

print('\nAll done.')
