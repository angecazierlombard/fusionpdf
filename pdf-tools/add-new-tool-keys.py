import re

path = r"c:\Documents\pdf-tools\js\lang.js"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

NEW_KEYS = {
    'fr': """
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
    redact_title: 'Caviarder PDF', redact_sub: 'Dessinez des rectangles noirs sur les zones sensibles à masquer définitivement.',
    redact_btn: 'Appliquer et télécharger', redact_hint: 'Dessinez des rectangles sur le PDF pour masquer le contenu.',
    redact_prev: 'Précédent', redact_next: 'Suivant', redact_clear: 'Effacer page',
    redact_success: 'Contenu caviardé !', redact_page: 'Page',
    ocr_title: 'OCR — Extraire texte', ocr_sub: 'Extrayez le texte d\'un PDF scanné grâce à la reconnaissance optique de caractères (OCR).',
    ocr_lang: 'Langue du document', ocr_btn: 'Lancer l\'OCR',
    ocr_processing: 'Traitement en cours…', ocr_success: 'Texte extrait !',
    ocr_copy: 'Copier le texte', ocr_download: 'Télécharger .txt', ocr_warning: 'Chargement du modèle OCR (~10 Mo) à la première utilisation.',
    page_title_flatten: 'Aplatir formulaire PDF — FusionPDF',
    page_title_insert_blank: 'Insérer pages blanches — FusionPDF',
    page_title_booklet: 'Imposition livret PDF — FusionPDF',
    page_title_nup: 'N pages par feuille — FusionPDF',
    page_title_redact: 'Caviarder PDF — FusionPDF',
    page_title_ocr: 'OCR extraction texte PDF — FusionPDF',""",

    'en': """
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
    page_title_ocr: 'OCR Extract Text from PDF — FusionPDF',""",

    'es': """
    flat_title: 'Aplanar formulario PDF', flat_sub: 'Convierte los campos de formulario interactivos en texto estático no editable.',
    flat_btn: 'Aplanar y descargar', flat_success: '¡Formulario aplanado!',
    iblank_title: 'Insertar páginas en blanco', iblank_sub: 'Inserta una página en blanco antes o después de cualquier página de tu PDF.',
    iblank_position: 'Posición', iblank_before: 'Antes de la página', iblank_after: 'Después de la página',
    iblank_page_label: 'Número de página', iblank_count: 'Número de páginas a insertar',
    iblank_btn: 'Insertar y descargar', iblank_success: '¡Páginas en blanco insertadas!',
    booklet_title: 'Imposición en folleto', booklet_sub: 'Reorganiza las páginas para impresión a doble cara y plegado en folleto.',
    booklet_btn: 'Crear folleto', booklet_success: '¡Folleto creado!',
    nup_title: 'N páginas por hoja', nup_sub: 'Coloca 4 páginas PDF por hoja A4 para ahorrar papel.',
    nup_btn: 'Crear PDF N-up', nup_success: '¡PDF N-up creado!',
    redact_title: 'Redactar PDF', redact_sub: 'Dibuja rectángulos negros sobre áreas sensibles para ocultar el contenido permanentemente.',
    redact_btn: 'Aplicar y descargar', redact_hint: 'Dibuja rectángulos en el PDF para redactar el contenido.',
    redact_prev: 'Anterior', redact_next: 'Siguiente', redact_clear: 'Limpiar página',
    redact_success: '¡Contenido redactado!', redact_page: 'Página',
    ocr_title: 'OCR — Extraer texto', ocr_sub: 'Extrae texto de un PDF escaneado usando reconocimiento óptico de caracteres (OCR).',
    ocr_lang: 'Idioma del documento', ocr_btn: 'Ejecutar OCR',
    ocr_processing: 'Procesando…', ocr_success: '¡Texto extraído!',
    ocr_copy: 'Copiar texto', ocr_download: 'Descargar .txt', ocr_warning: 'Cargando modelo OCR (~10 MB) en el primer uso.',
    page_title_flatten: 'Aplanar formulario PDF — FusionPDF',
    page_title_insert_blank: 'Insertar páginas en blanco PDF — FusionPDF',
    page_title_booklet: 'Imposición folleto PDF — FusionPDF',
    page_title_nup: 'N páginas por hoja PDF — FusionPDF',
    page_title_redact: 'Redactar PDF — FusionPDF',
    page_title_ocr: 'OCR extracción texto PDF — FusionPDF',""",

    'de': """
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
    page_title_ocr: 'OCR Text aus PDF extrahieren — FusionPDF',""",

    'pt': """
    flat_title: 'Achatar formulário PDF', flat_sub: 'Converta campos de formulário interativos em texto estático não editável.',
    flat_btn: 'Achatar e baixar', flat_success: 'Formulário achatado!',
    iblank_title: 'Inserir páginas em branco', iblank_sub: 'Insira uma página em branco antes ou depois de qualquer página do seu PDF.',
    iblank_position: 'Posição', iblank_before: 'Antes da página', iblank_after: 'Após a página',
    iblank_page_label: 'Número da página', iblank_count: 'Número de páginas a inserir',
    iblank_btn: 'Inserir e baixar', iblank_success: 'Páginas em branco inseridas!',
    booklet_title: 'Imposição em brochura', booklet_sub: 'Reorganize páginas para impressão frente e verso e dobragem em brochura.',
    booklet_btn: 'Criar brochura', booklet_success: 'Brochura criada!',
    nup_title: 'N páginas por folha', nup_sub: 'Disponha 4 páginas PDF por folha A4 para economizar papel.',
    nup_btn: 'Criar PDF N-up', nup_success: 'PDF N-up criado!',
    redact_title: 'Redigir PDF', redact_sub: 'Desenhe retângulos pretos sobre áreas sensíveis para ocultar o conteúdo permanentemente.',
    redact_btn: 'Aplicar e baixar', redact_hint: 'Desenhe retângulos no PDF para redigir conteúdo.',
    redact_prev: 'Anterior', redact_next: 'Próximo', redact_clear: 'Limpar página',
    redact_success: 'Conteúdo redigido!', redact_page: 'Página',
    ocr_title: 'OCR — Extrair texto', ocr_sub: 'Extraia texto de um PDF digitalizado usando reconhecimento óptico de caracteres (OCR).',
    ocr_lang: 'Idioma do documento', ocr_btn: 'Executar OCR',
    ocr_processing: 'Processando…', ocr_success: 'Texto extraído!',
    ocr_copy: 'Copiar texto', ocr_download: 'Baixar .txt', ocr_warning: 'Carregando modelo OCR (~10 MB) no primeiro uso.',
    page_title_flatten: 'Achatar formulário PDF — FusionPDF',
    page_title_insert_blank: 'Inserir páginas em branco no PDF — FusionPDF',
    page_title_booklet: 'Imposição brochura PDF — FusionPDF',
    page_title_nup: 'N páginas por folha PDF — FusionPDF',
    page_title_redact: 'Redigir PDF — FusionPDF',
    page_title_ocr: 'OCR extração texto PDF — FusionPDF',""",
}

# Insert after gray_success line in each language block
anchors = {
    'fr': "gray_btn: 'Convertir en niveaux de gris', gray_success: 'PDF converti en niveaux de gris !',\n    gray_title: 'PDF niveaux de gris'",
    'en': "gray_btn: 'Convert to Grayscale', gray_success: 'PDF converted to grayscale!'",
    'es': "gray_btn: 'Convertir a escala de grises', gray_success: '¡PDF convertido a escala de grises!'",
    'de': "gray_btn: 'In Graustufen umwandeln', gray_success: 'PDF in Graustufen umgewandelt!'",
    'pt': "gray_btn: 'Converter para tons de cinza', gray_success: 'PDF convertido para tons de cinza!'",
}

for lang, anchor in anchors.items():
    keys = NEW_KEYS[lang]
    # Check if already added
    if 'flat_title' in content and lang == 'fr':
        # Check specifically in FR block
        fr_start = content.find("  fr: {")
        fr_end = content.find("  en: {")
        if 'flat_title' in content[fr_start:fr_end]:
            print(f"SKIP {lang}: already has flat_title")
            continue

    if anchor in content:
        content = content.replace(anchor, anchor + keys, 1)
        print(f"OK: inserted new tool keys after gray_success in {lang}")
    else:
        print(f"WARNING: anchor not found for {lang}")
        # Try simpler anchor
        # Find gray_success for this lang
        idx = content.find(f"gray_success:")
        if idx > 0:
            # find end of that line
            end = content.find('\n', idx)
            content = content[:end+1] + keys + '\n' + content[end+1:]
            print(f"  -> used fallback insert for {lang}")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Done.")
