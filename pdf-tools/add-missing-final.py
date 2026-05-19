# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('js/lang.js', 'r', encoding='utf-8') as f:
    lang = f.read()

# Check which keys already exist to avoid duplicates
def has_key(text, key):
    import re
    return bool(re.search(r'\b' + re.escape(key) + r'\s*:', text))

EN_MISSING = {
    'all_pages': "'All pages'",
    'specific_pages': "'Specific pages'",
    'page_range_hint': "'e.g. 1-3, 5, 8-10'",
    'btn_choose': "'Choose a file'",
    'btn_choose_files': "'Choose files'",
    'choose_file_btn': "'Choose a file'",
    'download_btn': "'Download'",
    'drop_pdfs': "'Drop your PDFs here'",
    'drop_imgs': "'Drop your images here'",
    'drop_excel': "'Drop your Excel file here'",
    'scan_no_cam': "'Camera not available in this browser.'",
    'tag_conversion': "'Conversion'",
    'tag_edit': "'Edit'",
    'tag_fast': "'Fast'",
    'tag_handy': "'Handy'",
    'tag_new': "'New'",
    'tag_privacy': "'Privacy'",
    'tag_free': "'Free'",
    'tag_no_signup': "'No sign-up'",
    'word2pdf_success': "'PDF created successfully!'",
    'word2pdf_quality': "'Quality'",
    'extxt_copy': "'Copy text'",
    'preview_title': "'Preview'",
    'pdfa_info': "'Rasterisation ensures compatibility: all text is converted to image. Best for archiving.'",
    'pdfa_q_low': "'Low (smaller file)'",
    'repair_what': "'What the repair does:'",
    'split_range': "'Pages to extract'",
    'footer_company': "'About'",
    'footer_contact': "'Contact'",
    'footer_copyright': "'© 2026 FusionPDF. Free and open source.'",
    'footer_faq': "'FAQ'",
    'footer_legal': "'Legal'",
    'footer_terms': "'Terms of use'",
    'card_scan_title': "'Scan to PDF'",
    'excel2pdf_btn': "'Convert to PDF'",
    'hf_btn': "'Add & Download'",
    'meta_btn': "'Clean & Download'",
    'pn_success': "'Pages numbered!'",
    'unlock_btn': "'Unlock & Download'",
    'wm_btn': "'Add watermark'",
    'reorder_btn': "'Apply & Download'",
    'resize_btn': "'Resize & Download'",
    'reverse_btn': "'Reverse & Download'",
    'compress_btn': "'Compress & Download'",
}

ES_MISSING = {
    'all_pages': "'Todas las páginas'",
    'specific_pages': "'Páginas específicas'",
    'page_range_hint': "'ej: 1-3, 5, 8-10'",
    'btn_choose': "'Elegir archivo'",
    'btn_choose_files': "'Elegir archivos'",
    'choose_file_btn': "'Elegir archivo'",
    'download_btn': "'Descargar'",
    'drop_pdfs': "'Arrastra tus PDF aquí'",
    'drop_imgs': "'Arrastra tus imágenes aquí'",
    'drop_excel': "'Arrastra tu archivo Excel aquí'",
    'scan_no_cam': "'Cámara no disponible en este navegador.'",
    'tag_conversion': "'Conversión'",
    'tag_edit': "'Edición'",
    'tag_fast': "'Rápido'",
    'tag_handy': "'Práctico'",
    'tag_new': "'Nuevo'",
    'tag_privacy': "'Privacidad'",
    'tag_free': "'Gratis'",
    'tag_no_signup': "'Sin registro'",
    'word2pdf_success': "'¡PDF creado con éxito!'",
    'word2pdf_quality': "'Calidad'",
    'extxt_copy': "'Copiar texto'",
    'preview_title': "'Vista previa'",
    'pdfa_info': "'La rasterización garantiza la compatibilidad: todo el texto se convierte en imagen.'",
    'pdfa_q_low': "'Baja (archivo más pequeño)'",
    'repair_what': "'Lo que hace la reparación:'",
    'split_range': "'Páginas a extraer'",
    'footer_company': "'Información'",
    'footer_contact': "'Contacto'",
    'footer_copyright': "'© 2026 FusionPDF. Gratuito y de código abierto.'",
    'footer_faq': "'FAQ'",
    'footer_legal': "'Legal'",
    'footer_terms': "'Condiciones de uso'",
    'card_scan_title': "'Escanear a PDF'",
}

DE_MISSING = {
    'all_pages': "'Alle Seiten'",
    'specific_pages': "'Bestimmte Seiten'",
    'page_range_hint': "'z.B. 1-3, 5, 8-10'",
    'btn_choose': "'Datei auswählen'",
    'btn_choose_files': "'Dateien auswählen'",
    'choose_file_btn': "'Datei auswählen'",
    'download_btn': "'Herunterladen'",
    'drop_pdfs': "'PDFs hier ablegen'",
    'drop_imgs': "'Bilder hier ablegen'",
    'drop_excel': "'Excel-Datei hier ablegen'",
    'scan_no_cam': "'Kamera in diesem Browser nicht verfügbar.'",
    'tag_conversion': "'Konvertierung'",
    'tag_edit': "'Bearbeitung'",
    'tag_fast': "'Schnell'",
    'tag_handy': "'Praktisch'",
    'tag_new': "'Neu'",
    'tag_privacy': "'Datenschutz'",
    'tag_free': "'Kostenlos'",
    'tag_no_signup': "'Ohne Anmeldung'",
    'word2pdf_success': "'PDF erfolgreich erstellt!'",
    'word2pdf_quality': "'Qualität'",
    'extxt_copy': "'Text kopieren'",
    'preview_title': "'Vorschau'",
    'pdfa_info': "'Rasterisierung gewährleistet Kompatibilität: Gesamter Text wird in Bild umgewandelt.'",
    'pdfa_q_low': "'Niedrig (kleinere Datei)'",
    'repair_what': "'Was die Reparatur macht:'",
    'split_range': "'Seiten zum Extrahieren'",
    'footer_company': "'Informationen'",
    'footer_contact': "'Kontakt'",
    'footer_copyright': "'© 2026 FusionPDF. Kostenlos und Open Source.'",
    'footer_faq': "'FAQ'",
    'footer_legal': "'Rechtliches'",
    'footer_terms': "'Nutzungsbedingungen'",
    'card_scan_title': "'Scannen zu PDF'",
    'card_compress_title': "'PDF komprimieren'",
    'card_extxt_title': "'Text extrahieren'",
    'card_img2pdf_title': "'Bild zu PDF'",
    'card_repair_title': "'PDF reparieren'",
    'card_resize_title': "'Seitengröße ändern'",
    'card_reverse_title': "'Seiten umkehren'",
    'card_split_title': "'PDF aufteilen'",
    'card_unlock_title': "'PDF entsperren'",
    'card_watermark_title': "'Wasserzeichen'",
    'card_word2pdf_title': "'Word zu PDF'",
    'excel2pdf_btn': "'In PDF konvertieren'",
    'reorder_btn': "'Anwenden & herunterladen'",
    'resize_btn': "'Ändern & herunterladen'",
    'reverse_btn': "'Umkehren & herunterladen'",
    'hf_btn': "'Hinzufügen & herunterladen'",
    'meta_btn': "'Bereinigen & herunterladen'",
    'pn_success': "'Seiten nummeriert!'",
    'unlock_btn': "'Entsperren & herunterladen'",
    'wm_btn': "'Wasserzeichen hinzufügen'",
    'compress_btn': "'Komprimieren & herunterladen'",
}

PT_MISSING = {
    'all_pages': "'Todas as páginas'",
    'specific_pages': "'Páginas específicas'",
    'page_range_hint': "'ex: 1-3, 5, 8-10'",
    'btn_choose': "'Escolher ficheiro'",
    'btn_choose_files': "'Escolher ficheiros'",
    'choose_file_btn': "'Escolher ficheiro'",
    'download_btn': "'Transferir'",
    'drop_pdfs': "'Arrasta os teus PDFs aqui'",
    'drop_imgs': "'Arrasta as tuas imagens aqui'",
    'drop_excel': "'Arrasta o teu ficheiro Excel aqui'",
    'scan_no_cam': "'Câmara não disponível neste navegador.'",
    'tag_conversion': "'Conversão'",
    'tag_edit': "'Edição'",
    'tag_fast': "'Rápido'",
    'tag_handy': "'Prático'",
    'tag_new': "'Novo'",
    'tag_privacy': "'Privacidade'",
    'tag_free': "'Grátis'",
    'tag_no_signup': "'Sem registo'",
    'word2pdf_success': "'PDF criado com sucesso!'",
    'word2pdf_quality': "'Qualidade'",
    'extxt_copy': "'Copiar texto'",
    'preview_title': "'Pré-visualização'",
    'pdfa_info': "'A rasterização garante compatibilidade: todo o texto é convertido em imagem.'",
    'pdfa_q_low': "'Baixa (ficheiro mais pequeno)'",
    'repair_what': "'O que a reparação faz:'",
    'split_range': "'Páginas a extrair'",
    'footer_company': "'Informações'",
    'footer_contact': "'Contacto'",
    'footer_copyright': "'© 2026 FusionPDF. Gratuito e open source.'",
    'footer_faq': "'FAQ'",
    'footer_legal': "'Legal'",
    'footer_terms': "'Termos de utilização'",
    'card_scan_title': "'Digitalizar para PDF'",
    'card_compress_title': "'Comprimir PDF'",
    'card_extxt_title': "'Extrair texto'",
    'card_img2pdf_title': "'Imagem para PDF'",
    'card_repair_title': "'Reparar PDF'",
    'card_resize_title': "'Redimensionar página'",
    'card_reverse_title': "'Inverter páginas'",
    'card_split_title': "'Dividir PDF'",
    'card_unlock_title': "'Desbloquear PDF'",
    'card_watermark_title': "'Marca de agua PDF'",
    'card_word2pdf_title': "'Word para PDF'",
    'compress_btn': "'Comprimir e transferir'",
    'hf_btn': "'Adicionar e transferir'",
    'meta_btn': "'Limpar e transferir'",
    'pn_success': "'Páginas numeradas!'",
    'unlock_btn': "'Desbloquear e transferir'",
    'wm_btn': "'Adicionar marca de agua'",
    'reorder_btn': "'Aplicar e transferir'",
    'resize_btn': "'Redimensionar e transferir'",
    'reverse_btn': "'Inverter e transferir'",
}

# Build insertion strings, skipping already-present keys
def build_insert(missing_dict, indent, existing_block):
    lines = []
    for k, v in missing_dict.items():
        if k + ':' not in existing_block and k + ' :' not in existing_block:
            lines.append(f'{indent}{k}: {v},')
    return '\n'.join(lines) + '\n' if lines else ''

# Find each block
en_start = lang.find('en: {')
en_end = lang.find('// ===== Spanish')
en_block = lang[en_start:en_end]

es_start = lang.find('T.es = {')
es_end = lang.find('// ===== German')
es_block = lang[es_start:es_end]

de_start = lang.find('T.de = {')
de_end = lang.find('// ===== Portuguese')
de_block = lang[de_start:de_end]

pt_start = lang.find('T.pt = {')
pt_end = lang.rfind('const LANGS')
pt_block = lang[pt_start:pt_end]

# Build insertions
en_insert = build_insert(EN_MISSING, '    ', en_block)
es_insert = build_insert(ES_MISSING, '  ', es_block)
de_insert = build_insert(DE_MISSING, '  ', de_block)
pt_insert = build_insert(PT_MISSING, '  ', pt_block)

# Insert before closing }; of each block
EN_ANCHOR = '  }\n};\n\n// ===== Spanish'
ES_ANCHOR = '\n};\n\n// ===== German'
DE_ANCHOR = '\n};\n\n// ===== Portuguese'
PT_ANCHOR = '\n};\n\nconst LANGS'

if en_insert:
    lang = lang.replace(EN_ANCHOR, en_insert + EN_ANCHOR, 1)
    print(f'EN: added {en_insert.count(chr(10))} keys')
else:
    print('EN: nothing to add')

if es_insert:
    lang = lang.replace(ES_ANCHOR, '\n' + es_insert + '};\n\n// ===== German', 1)
    print(f'ES: added {es_insert.count(chr(10))} keys')
else:
    print('ES: nothing to add')

if de_insert:
    lang = lang.replace(DE_ANCHOR, '\n' + de_insert + '};\n\n// ===== Portuguese', 1)
    print(f'DE: added {de_insert.count(chr(10))} keys')
else:
    print('DE: nothing to add')

if pt_insert:
    lang = lang.replace(PT_ANCHOR, '\n' + pt_insert + '};\n\nconst LANGS', 1)
    print(f'PT: added {pt_insert.count(chr(10))} keys')
else:
    print('PT: nothing to add')

with open('js/lang.js', 'w', encoding='utf-8') as f:
    f.write(lang)
print('Done.')
