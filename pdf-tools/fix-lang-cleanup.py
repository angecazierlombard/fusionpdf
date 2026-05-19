import sys
sys.stdout.reconfigure(encoding='utf-8')

path = r"c:\Documents\pdf-tools\js\lang.js"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# ── 1. Fix FR block ──────────────────────────────────────────────────────────
# The corrupted section is between the first FR gray_success and cat_all.
# We need to:
#   a) Remove lines 264-340 (DE/EN/broken-FR insertions + duplicate gray lines)
#   b) Insert correct FR keys after the first gray_success

FR_GRAY_END = "gray_btn: 'Convertir en niveaux de gris', gray_success: 'PDF converti en niveaux de gris !',"
CAT_ALL_FR  = "    cat_all: 'Tout',"

fr_gray_pos = content.find(FR_GRAY_END)
cat_all_pos = content.find(CAT_ALL_FR, fr_gray_pos)

if fr_gray_pos < 0 or cat_all_pos < 0:
    print("ERROR: FR anchors not found")
else:
    # Find end of FR_GRAY_END line
    fr_gray_line_end = content.find('\n', fr_gray_pos) + 1
    # Remove everything from that newline up to cat_all, replace with FR new keys
    FR_NEW_KEYS = """
    flat_title: 'Aplatir formulaire PDF', flat_sub: 'Convertissez les champs de formulaire interactifs en texte statique non modifiable.',
    flat_btn: 'Aplatir et télécharger', flat_success: 'Formulaire aplati !',
    iblank_title: 'Insérer pages blanches', iblank_sub: 'Insérez une page blanche avant ou après une page de votre choix.',
    iblank_position: 'Position', iblank_before: 'Avant la page', iblank_after: 'Après la page',
    iblank_page_label: 'Numéro de page', iblank_count: 'Nombre de pages à insérer',
    iblank_btn: 'Insérer et télécharger', iblank_success: 'Pages blanches insérées !',
    booklet_title: 'Imposition en livret', booklet_sub: 'Réorganisez les pages pour impression recto-verso et pliage en livret.',
    booklet_btn: 'Créer livret', booklet_success: 'Livret créé !',
    nup_title: 'N pages par feuille', nup_sub: 'Disposez 4 pages PDF par feuille A4 pour économiser du papier.',
    nup_btn: 'Créer N-up PDF', nup_success: 'PDF N-up créé !',
    redact_title: 'Caviarder PDF', redact_sub: "Dessinez des rectangles noirs sur les zones sensibles à masquer définitivement.",
    redact_btn: 'Appliquer et télécharger', redact_hint: 'Dessinez des rectangles sur le PDF pour masquer le contenu.',
    redact_prev: 'Précédent', redact_next: 'Suivant', redact_clear: 'Effacer page',
    redact_success: 'Contenu caviardé !', redact_page: 'Page',
    ocr_title: 'OCR — Extraire texte', ocr_sub: "Extrayez le texte d'un PDF scanné grâce à la reconnaissance optique de caractères (OCR).",
    ocr_lang: 'Langue du document', ocr_btn: "Lancer l'OCR",
    ocr_processing: 'Traitement en cours…', ocr_success: 'Texte extrait !',
    ocr_copy: 'Copier le texte', ocr_download: 'Télécharger .txt', ocr_warning: 'Chargement du modèle OCR (~10 Mo) à la première utilisation.',
    page_title_flatten: 'Aplatir formulaire PDF — FusionPDF',
    page_title_insert_blank: 'Insérer pages blanches — FusionPDF',
    page_title_booklet: 'Imposition livret PDF — FusionPDF',
    page_title_nup: 'N pages par feuille — FusionPDF',
    page_title_redact: 'Caviarder PDF — FusionPDF',
    page_title_ocr: 'OCR extraction texte PDF — FusionPDF',
"""
    content = content[:fr_gray_line_end] + FR_NEW_KEYS + content[cat_all_pos:]
    print("OK: FR block fixed")

# ── 2. Fix EN block ──────────────────────────────────────────────────────────
EN_GRAY_END = "gray_success: 'PDF converted to grayscale!',"
CAT_ALL_EN  = "        cat_all: 'All',"

en_start = content.find('  en: {')
en_gray_pos = content.find(EN_GRAY_END, en_start)
cat_all_en_pos = content.find(CAT_ALL_EN, en_gray_pos)

if en_gray_pos < 0 or cat_all_en_pos < 0:
    print("ERROR: EN anchors not found")
else:
    # Check if flat_title already in EN block
    en_end_check = content.find('T.es = {', en_start)
    en_block = content[en_start:en_end_check]
    if 'flat_title' in en_block:
        print("SKIP: EN already has flat_title")
    else:
        en_gray_line_end = content.find('\n', en_gray_pos) + 1
        EN_NEW_KEYS = """
    flat_title: 'Flatten PDF Form', flat_sub: 'Convert interactive form fields into static non-editable text.',
    flat_btn: 'Flatten & Download', flat_success: 'Form flattened!',
    iblank_title: 'Insert Blank Pages', iblank_sub: 'Insert a blank page before or after any page in your PDF.',
    iblank_position: 'Position', iblank_before: 'Before page', iblank_after: 'After page',
    iblank_page_label: 'Page number', iblank_count: 'Number of pages to insert',
    iblank_btn: 'Insert & Download', iblank_success: 'Blank pages inserted!',
    booklet_title: 'Booklet Imposition', booklet_sub: 'Reorder pages for duplex printing and folding into a booklet.',
    booklet_btn: 'Create Booklet', booklet_success: 'Booklet created!',
    nup_title: 'N Pages per Sheet', nup_sub: 'Arrange 4 PDF pages per A4 sheet to save paper.',
    nup_btn: 'Create N-up PDF', nup_success: 'N-up PDF created!',
    redact_title: 'Redact PDF', redact_sub: 'Draw black rectangles over sensitive areas to permanently hide content.',
    redact_btn: 'Apply & Download', redact_hint: 'Draw rectangles on the PDF to redact content.',
    redact_prev: 'Previous', redact_next: 'Next', redact_clear: 'Clear page',
    redact_success: 'Content redacted!', redact_page: 'Page',
    ocr_title: 'OCR — Extract Text', ocr_sub: 'Extract text from a scanned PDF using optical character recognition (OCR).',
    ocr_lang: 'Document language', ocr_btn: 'Run OCR',
    ocr_processing: 'Processing…', ocr_success: 'Text extracted!',
    ocr_copy: 'Copy text', ocr_download: 'Download .txt', ocr_warning: 'Loading OCR model (~10 MB) on first use.',
    page_title_flatten: 'Flatten PDF Form — FusionPDF',
    page_title_insert_blank: 'Insert Blank Pages in PDF — FusionPDF',
    page_title_booklet: 'PDF Booklet Imposition — FusionPDF',
    page_title_nup: 'N Pages per Sheet PDF — FusionPDF',
    page_title_redact: 'Redact PDF — FusionPDF',
    page_title_ocr: 'OCR Extract Text from PDF — FusionPDF',
"""
        content = content[:en_gray_line_end] + EN_NEW_KEYS + content[cat_all_en_pos:]
        print("OK: EN block updated")

# ── 3. Fix DE block ──────────────────────────────────────────────────────────
DE_GRAY_END = "gray_success: 'PDF in Graustufen konvertiert!',"
CAT_ALL_DE  = "      cat_all: 'Alle',"

de_start = content.find('T.de = {')
de_gray_pos = content.find(DE_GRAY_END, de_start)
cat_all_de_pos = content.find(CAT_ALL_DE, de_gray_pos)

if de_gray_pos < 0 or cat_all_de_pos < 0:
    print("ERROR: DE anchors not found")
else:
    de_end_check = content.find('T.pt = {', de_start)
    de_block = content[de_start:de_end_check]
    if 'flat_title' in de_block:
        print("SKIP: DE already has flat_title")
    else:
        de_gray_line_end = content.find('\n', de_gray_pos) + 1
        DE_NEW_KEYS = """
    flat_title: 'PDF-Formular reduzieren', flat_sub: 'Wandelt interaktive Formularfelder in statischen, nicht bearbeitbaren Text um.',
    flat_btn: 'Reduzieren & herunterladen', flat_success: 'Formular reduziert!',
    iblank_title: 'Leerseiten einfügen', iblank_sub: 'Füge vor oder nach einer beliebigen Seite deines PDFs eine Leerseite ein.',
    iblank_position: 'Position', iblank_before: 'Vor Seite', iblank_after: 'Nach Seite',
    iblank_page_label: 'Seitennummer', iblank_count: 'Anzahl einzufügender Seiten',
    iblank_btn: 'Einfügen & herunterladen', iblank_success: 'Leerseiten eingefügt!',
    booklet_title: 'Broschüren-Imposition', booklet_sub: 'Ordne Seiten für beidseitigen Druck und Faltung als Broschüre neu an.',
    booklet_btn: 'Broschüre erstellen', booklet_success: 'Broschüre erstellt!',
    nup_title: 'N Seiten pro Blatt', nup_sub: 'Ordne 4 PDF-Seiten auf einem A4-Blatt an, um Papier zu sparen.',
    nup_btn: 'N-up PDF erstellen', nup_success: 'N-up PDF erstellt!',
    redact_title: 'PDF schwärzen', redact_sub: 'Zeichne schwarze Rechtecke über sensible Bereiche, um den Inhalt dauerhaft zu verbergen.',
    redact_btn: 'Anwenden & herunterladen', redact_hint: 'Zeichne Rechtecke auf dem PDF, um Inhalte zu schwärzen.',
    redact_prev: 'Zurück', redact_next: 'Weiter', redact_clear: 'Seite leeren',
    redact_success: 'Inhalt geschwärzt!', redact_page: 'Seite',
    ocr_title: 'OCR — Text extrahieren', ocr_sub: 'Extrahiere Text aus einem gescannten PDF mittels optischer Zeichenerkennung (OCR).',
    ocr_lang: 'Dokumentsprache', ocr_btn: 'OCR starten',
    ocr_processing: 'Verarbeitung…', ocr_success: 'Text extrahiert!',
    ocr_copy: 'Text kopieren', ocr_download: '.txt herunterladen', ocr_warning: 'OCR-Modell wird beim ersten Mal geladen (~10 MB).',
    page_title_flatten: 'PDF-Formular reduzieren — FusionPDF',
    page_title_insert_blank: 'Leerseiten in PDF einfügen — FusionPDF',
    page_title_booklet: 'PDF Broschüren-Imposition — FusionPDF',
    page_title_nup: 'N Seiten pro Blatt PDF — FusionPDF',
    page_title_redact: 'PDF schwärzen — FusionPDF',
    page_title_ocr: 'OCR Text aus PDF extrahieren — FusionPDF',
"""
        content = content[:de_gray_line_end] + DE_NEW_KEYS + content[cat_all_de_pos:]
        print("OK: DE block updated")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

# Verify
with open(path, 'r', encoding='utf-8') as f:
    c2 = f.read()
for lang_marker, key in [('  fr: {', 'flat_title'), ('  en: {', 'flat_title'), ('T.es = {', 'flat_title'), ('T.de = {', 'flat_title'), ('T.pt = {', 'flat_title')]:
    start = c2.find(lang_marker)
    end_markers = ['  en: {', 'T.es = {', 'T.de = {', 'T.pt = {', '// =====']
    end = len(c2)
    for em in end_markers:
        pos = c2.find(em, start + 10)
        if pos > 0 and pos < end:
            end = pos
    block = c2[start:end]
    found = key in block
    dups = block.count('flat_title')
    print(f"  {lang_marker}: flat_title={'YES' if found else 'NO'}, count={dups}")
print("Done.")
