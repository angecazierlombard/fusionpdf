import sys
sys.stdout.reconfigure(encoding='utf-8')

path = r"c:\Documents\pdf-tools\js\lang.js"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

CARD_KEYS = {
    'fr': {
        'anchor': "card_duppage_title: 'Dupliquer des pages', card_duppage_desc: 'Sélectionnez les pages à dupliquer et insérez des copies.'",
        'keys': "\n    card_flatten_title: 'Aplatir formulaire', card_flatten_desc: 'Convertit les champs de formulaire en texte statique non modifiable.',\n    card_iblank_title: 'Insérer pages blanches', card_iblank_desc: 'Insérez des pages blanches avant ou après n\\'importe quelle page.',\n    card_booklet_title: 'Livret PDF', card_booklet_desc: 'Réorganisez pour impression recto-verso et pliage en livret.',\n    card_nup_title: 'N pages par feuille', card_nup_desc: 'Disposez 4 pages PDF par feuille pour économiser du papier.',\n    card_redact_title: 'Caviarder PDF', card_redact_desc: 'Masquez définitivement le contenu sensible avec des rectangles noirs.',\n    card_ocr_title: 'OCR — Extraire texte', card_ocr_desc: 'Extrayez le texte d\\'un PDF scanné par reconnaissance optique.',",
    },
    'en': {
        'anchor': "card_duppage_title: 'Duplicate pages', card_duppage_desc: 'Select pages to duplicate and insert copies.'",
        'keys': "\n    card_flatten_title: 'Flatten PDF Form', card_flatten_desc: 'Convert interactive form fields into static non-editable text.',\n    card_iblank_title: 'Insert Blank Pages', card_iblank_desc: 'Insert blank pages before or after any page in your PDF.',\n    card_booklet_title: 'Booklet Imposition', card_booklet_desc: 'Reorder pages for duplex printing and folding into a booklet.',\n    card_nup_title: 'N Pages per Sheet', card_nup_desc: 'Arrange 4 PDF pages per A4 sheet to save paper.',\n    card_redact_title: 'Redact PDF', card_redact_desc: 'Permanently hide sensitive content by drawing black rectangles.',\n    card_ocr_title: 'OCR — Extract Text', card_ocr_desc: 'Extract text from a scanned PDF using optical character recognition.',",
    },
    'es': {
        'anchor': "card_duppage_title: 'Duplicar páginas', card_duppage_desc: 'Selecciona páginas a duplicar e inserta copias.'",
        'keys': "\n    card_flatten_title: 'Aplanar formulario', card_flatten_desc: 'Convierte los campos de formulario en texto estático no editable.',\n    card_iblank_title: 'Insertar páginas en blanco', card_iblank_desc: 'Inserta páginas en blanco antes o después de cualquier página.',\n    card_booklet_title: 'Folleto PDF', card_booklet_desc: 'Reorganiza para impresión a doble cara y plegado en folleto.',\n    card_nup_title: 'N páginas por hoja', card_nup_desc: 'Organiza 4 páginas PDF por hoja A4 para ahorrar papel.',\n    card_redact_title: 'Redactar PDF', card_redact_desc: 'Oculta permanentemente el contenido sensible con rectángulos negros.',\n    card_ocr_title: 'OCR — Extraer texto', card_ocr_desc: 'Extrae texto de un PDF escaneado mediante reconocimiento óptico.',",
    },
    'de': {
        'anchor': "card_duppage_title: 'Seiten duplizieren', card_duppage_desc: 'Wähle Seiten zum Duplizieren und füge Kopien ein.'",
        'keys': "\n    card_flatten_title: 'PDF-Formular reduzieren', card_flatten_desc: 'Wandelt Formularfelder in statischen, nicht bearbeitbaren Text um.',\n    card_iblank_title: 'Leerseiten einfügen', card_iblank_desc: 'Füge Leerseiten vor oder nach einer beliebigen Seite ein.',\n    card_booklet_title: 'Broschüre PDF', card_booklet_desc: 'Seiten für beidseitigen Druck und Faltung als Broschüre anordnen.',\n    card_nup_title: 'N Seiten pro Blatt', card_nup_desc: '4 PDF-Seiten auf einem A4-Blatt anordnen, um Papier zu sparen.',\n    card_redact_title: 'PDF schwärzen', card_redact_desc: 'Sensible Inhalte dauerhaft mit schwarzen Rechtecken verbergen.',\n    card_ocr_title: 'OCR — Text extrahieren', card_ocr_desc: 'Text aus einem gescannten PDF per optischer Zeichenerkennung extrahieren.',",
    },
    'pt': {
        'anchor': "card_duppage_title: 'Duplicar páginas', card_duppage_desc: 'Selecione páginas para duplicar e insira cópias.'",
        'keys': "\n    card_flatten_title: 'Achatar formulário', card_flatten_desc: 'Converta campos de formulário em texto estático não editável.',\n    card_iblank_title: 'Inserir páginas em branco', card_iblank_desc: 'Insira páginas em branco antes ou após qualquer página do PDF.',\n    card_booklet_title: 'Brochura PDF', card_booklet_desc: 'Reorganize para impressão frente e verso e dobragem em brochura.',\n    card_nup_title: 'N páginas por folha', card_nup_desc: 'Disponha 4 páginas PDF por folha A4 para economizar papel.',\n    card_redact_title: 'Redigir PDF', card_redact_desc: 'Oculte permanentemente conteúdo sensível com retângulos pretos.',\n    card_ocr_title: 'OCR — Extrair texto', card_ocr_desc: 'Extraia texto de um PDF digitalizado por reconhecimento óptico.',",
    },
}

for lang, info in CARD_KEYS.items():
    anchor = info['anchor']
    keys = info['keys']
    if anchor in content:
        # Check if already added
        anchor_pos = content.find(anchor)
        end_of_line = content.find('\n', anchor_pos)
        after = content[end_of_line:end_of_line+50]
        if 'card_flatten_title' in content[anchor_pos:anchor_pos+500]:
            print(f"SKIP {lang}: already has card_flatten_title nearby")
            continue
        content = content[:end_of_line] + keys + content[end_of_line:]
        print(f"OK: card keys added for {lang}")
    else:
        print(f"WARNING: anchor not found for {lang}: {anchor[:60]}...")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

# Verify
with open(path, 'r', encoding='utf-8') as f:
    c2 = f.read()
for lang_marker in ['  fr: {', '  en: {', 'T.es = {', 'T.de = {', 'T.pt = {']:
    start = c2.find(lang_marker)
    end_markers = ['  en: {', 'T.es = {', 'T.de = {', 'T.pt = {', '// =====', '// Skip']
    end = len(c2)
    for em in end_markers:
        pos = c2.find(em, start + 10)
        if pos > 0 and pos < end:
            end = pos
    block = c2[start:end]
    found = 'card_flatten_title' in block
    print(f"  {lang_marker}: card_flatten_title={'YES' if found else 'NO'}")
print("Done.")
