# -*- coding: utf-8 -*-
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
DIR = r'c:\Documents\pdf-tools'

# ─────────────────────────────────────────────────────────────────────────────
# 1. Update lang.js: LANG_LABELS, LANGS, add T.it
# ─────────────────────────────────────────────────────────────────────────────
with open(os.path.join(DIR, 'js', 'lang.js'), 'r', encoding='utf-8') as f:
    lang = f.read()

# Update LANG_LABELS
lang = lang.replace(
    "LANG_LABELS = {fr:'FR 🇫🇷', en:'EN 🇬🇧', es:'ES 🇪🇸', de:'DE 🇩🇪', pt:'PT 🇵🇹'};",
    "LANG_LABELS = {fr:'Français 🇫🇷', en:'English 🇬🇧', es:'Español 🇪🇸', de:'Deutsch 🇩🇪', pt:'Português 🇵🇹', it:'Italiano 🇮🇹'};",
    1
)
print('LANG_LABELS updated')

# Update LANGS array
lang = lang.replace(
    "const LANGS = ['fr','en','es','de','pt'];",
    "const LANGS = ['fr','en','es','de','pt','it'];",
    1
)
print('LANGS updated')

# Add T.it block before "const LANGS" line
IT_BLOCK = """
// ===== Italian =====
T.it = {
  back: '← Tutti gli strumenti',
  drop_pdf: 'Trascina il tuo PDF qui',
  drop_pdfs: 'Trascina i tuoi PDF qui',
  drop_imgs: 'Trascina le tue immagini qui',
  drop_excel: 'Trascina il tuo file Excel qui',
  drop_or: 'o clicca per selezionare',
  btn_choose: 'Scegli un file',
  btn_choose_files: 'Scegli i file',
  btn_choose_imgs: 'Scegli le immagini',
  choose_file_btn: 'Scegli un file',
  download_btn: 'Scarica',
  processing: 'Elaborazione in corso…',
  options_title: 'Opzioni',
  preview_title: 'Anteprima',
  all_pages: 'Tutte le pagine',
  specific_pages: 'Pagine specifiche',
  page_range_hint: 'es: 1-3, 5, 8-10',
  page_range_label: 'Intervallo di pagine',
  page_count: 'pagina/e',
  err_generic: 'Si è verificato un errore. Assicurati che il file sia un PDF valido.',
  scan_no_cam: 'Fotocamera non disponibile in questo browser.',
  step_upload: 'Scegli', step_process: 'Elabora', step_download: 'Scarica',
  tag_conversion: 'Conversione', tag_edit: 'Modifica', tag_fast: 'Veloce',
  tag_handy: 'Pratico', tag_new: 'Nuovo', tag_privacy: 'Privacy',
  tag_free: 'Gratis', tag_no_signup: 'Senza registrazione', tag_popular: 'Popolare',
  tag_local: 'Locale', tag_rgpd: 'GDPR',
  hero_title: 'Strumenti PDF gratuiti', hero_sub: '100% nel tuo browser. Privato, veloce, gratuito.',
  hero_badge: 'Nessun upload — elaborazione locale',
  stat_tools: 'strumenti', stat_free: 'gratuito', stat_langs: 'lingue', stat_upload: 'nessun upload',
  search_placeholder: 'Cerca uno strumento…', no_tool_found: 'Nessuno strumento trovato.',
  cat_all: 'Tutti', cat_organise: 'Organizza', cat_convert: 'Converti', cat_edit: 'Modifica', cat_optimise: 'Ottimizza', cat_security: 'Sicurezza',
  trust_title: 'Perché FusionPDF?',
  trust_local_title: 'Locale', trust_local_desc: 'I file non lasciano mai il tuo browser.',
  trust_free_title: 'Gratuito', trust_free_desc: 'Nessun abbonamento, nessun limite.',
  trust_fast_title: 'Veloce', trust_fast_desc: 'Nessun caricamento = nessuna attesa.',
  trust_rgpd_title: 'Privacy', trust_rgpd_desc: 'Conforme GDPR. Nessun dato raccolto.',
  related_title: 'Strumenti correlati',
  merge_title: 'Unisci PDF', merge_sub: 'Combina più PDF in un unico documento.', merge_btn: 'Unisci e scarica', merge_success: 'PDF unito!', merge_add_more: 'Aggiungi altri', merge_clear_all: 'Cancella tutto', merge_drag_hint: 'Trascina per riordinare',
  split_title: 'Dividi PDF', split_sub: 'Estrai pagine o dividi in singoli file.', split_btn: 'Elabora e scarica', split_mode: 'Modalità', split_sep: 'Dividi ogni pagina', split_extract: 'Estrai pagine', split_opts: 'Opzioni', split_range: 'Pagine da estrarre',
  compress_title: 'Comprimi PDF', compress_sub: 'Riduci la dimensione del PDF.', compress_btn: 'Comprimi e scarica', compress_success: 'PDF compresso!', compress_quality: 'Qualità', compress_q_high: 'Alta (file più grande)', compress_q_med: 'Media (consigliata)', compress_q_low: 'Bassa (file più piccolo)',
  rotate_title: 'Ruota PDF', rotate_sub: 'Ruota tutte le pagine o una selezione.', rotate_btn: 'Ruota e scarica', rotate_success: 'PDF ruotato!', rotate_dir: 'Direzione', rotate_90cw: '90° orario', rotate_90ccw: '90° antiorario', rotate_180: '180°', rotate_pages: 'Pagine', rotate_opts: 'Opzioni',
  reorder_title: 'Riordina pagine', reorder_sub: 'Trascina le miniature per riordinare le pagine.', reorder_btn: 'Applica e scarica',
  delete_pages_title: 'Elimina pagine', delete_pages_sub: 'Rimuovi pagine specifiche dal tuo PDF.',
  reverse_title: 'Inverti pagine', reverse_sub: 'Inverti l\'ordine di tutte le pagine.', reverse_btn: 'Inverti e scarica', reverse_success: 'Pagine invertite!',
  duplicate_title: 'Duplica pagine', duplicate_sub: 'Duplica pagine selezionate.',
  img2pdf_title: 'Immagini in PDF', img2pdf_sub: 'Converti immagini JPG, PNG o WEBP in PDF.', img2pdf_btn: 'Converti in PDF', img2pdf_size: 'Formato', img2pdf_size_a4: 'A4', img2pdf_size_img: 'Dimensione immagine', img2pdf_size_lt: 'Letter', img2pdf_margin: 'Margine', img2pdf_quality: 'Qualità', img2pdf_types: 'JPG, PNG, WEBP, GIF',
  pdf2img_title: 'PDF in immagini', pdf2img_sub: 'Converti ogni pagina in PNG.', pdf2img_btn: 'Converti e scarica', pdf2img_pages: 'Pagine', pdf2img_scale: 'Scala', pdf2img_range: 'Intervallo',
  grayscale_title: 'PDF in scala di grigi', grayscale_sub: 'Converti tutte le pagine in scala di grigi.', gray_title: 'PDF in scala di grigi', gray_sub: 'Converti in scala di grigi per risparmiare inchiostro.', gray_btn: 'Converti in scala di grigi', gray_success: 'PDF convertito!', gray_quality: 'Qualità di rendering', gray_mode: 'Modalità', gray_mode_gray: 'Scala di grigi', gray_mode_bw: 'Bianco e nero puro',
  watermark_title: 'Filigrana PDF', wm_title: 'Filigrana PDF', wm_sub: 'Aggiungi una filigrana di testo a tutte le pagine.', wm_btn: 'Aggiungi filigrana', wm_text_label: 'Testo filigrana', wm_size: 'Dimensione', wm_opacity: 'Opacità', wm_angle: 'Angolo', wm_color: 'Colore', wm_red: 'Rosso', wm_gray: 'Grigio', wm_black: 'Nero', wm_blue: 'Blu', wm_diag1: '45° diagonale', wm_horiz: '0° orizzontale', wm_diag2: '-45° diagonale',
  protect_title: 'Proteggi PDF', protect_sub: 'Aggiungi una password al tuo PDF.', protect_btn: 'Proteggi e scarica', protect_success: 'PDF protetto!', protect_pass: 'Password', protect_pass_ph: 'Inserisci la password…', protect_confirm: 'Conferma password', protect_confirm_ph: 'Conferma…', protect_mismatch: 'Le password non corrispondono.', protect_empty_pass: 'Inserisci una password.', protect_quality: 'Qualità', protect_q_high: 'Alta', protect_q_med: 'Media', protect_q_low: 'Bassa',
  unlock_title: 'Sblocca PDF', unlock_sub: 'Rimuovi la password dal PDF.', unlock_btn: 'Sblocca e scarica', unlock_success: 'PDF sbloccato!', unlock_pass: 'Password attuale', unlock_pass_ph: 'Inserisci la password…', unlock_hint: 'PDF protetto da password',
  sign_title: 'Firma PDF', sign_sub: 'Disegna la tua firma e aggiungila al PDF.', sign_btn: 'Aggiungi firma e scarica', sign_success: 'Firma aggiunta!', sign_draw: 'Disegna la firma', sign_clear: 'Cancella', sign_size: 'Dimensione', sign_opacity: 'Opacità', sign_pages: 'Pagine', sign_pos: 'Posizione', sign_first_page: 'Prima pagina', sign_last_page: 'Ultima pagina',
  pgnums_title: 'Numera pagine', pn_title: 'Numera pagine', pn_sub: 'Aggiungi numeri di pagina al tuo PDF.', pn_btn: 'Numera e scarica', pn_success: 'Pagine numerate!', pn_pos: 'Posizione', pn_size: 'Dimensione', pn_color: 'Colore', pn_color_black: 'Nero', pn_color_blue: 'Blu', pn_color_gray: 'Grigio', pn_margin: 'Margine', pn_start: 'Inizia da', pn_format: 'Formato', pn_custom: 'Personalizzato…', pn_custom_label: 'Formato personalizzato', pn_custom_hint: 'es: Pag. {n}', pn_bc: 'Centro basso', pn_bl: 'Sinistra bassa', pn_br: 'Destra bassa', pn_tc: 'Centro alto', pn_tl: 'Sinistra alta', pn_tr: 'Destra alta',
  hf_title: 'Intestazione e piè di pagina', hf_sub: 'Aggiungi testo personalizzato.', hf_btn: 'Aggiungi e scarica', hf_success: 'Intestazione/piè aggiunto!', hf_header_label: 'Intestazione', hf_header_ph: 'Testo intestazione…', hf_footer_label: 'Piè di pagina', hf_footer_ph: 'Testo piè…', hf_size: 'Dimensione', hf_color: 'Colore', hf_margin: 'Margine', hf_hint: 'Lascia vuoto per omettere',
  meta_title: 'Pulisci metadati', meta_sub: 'Rimuovi autore, titolo e altri metadati.', meta_btn: 'Pulisci e scarica', meta_success: 'Metadati rimossi!', meta_what: 'Dati rimossi:', meta_f1: 'Autore', meta_f2: 'Titolo', meta_f3: 'Soggetto', meta_f4: 'Parole chiave', meta_f5: 'Produttore', meta_f6: 'Creatore',
  resize_title: 'Ridimensiona pagine', resize_sub: 'Modifica il formato di tutte le pagine.', resize_btn: 'Ridimensiona e scarica', resize_success: 'PDF ridimensionato!', resize_format: 'Formato', resize_orient: 'Orientamento', resize_portrait: 'Verticale', resize_landscape: 'Orizzontale', resize_custom: 'Personalizzato', resize_width: 'Larghezza (mm)', resize_height: 'Altezza (mm)',
  crop_title: 'Ritaglia PDF', crop_sub: 'Ritaglia i margini di ogni pagina.', crop_btn: 'Ritaglia e scarica', crop_success: 'PDF ritagliato!', crop_margins: 'Margini', crop_top: 'Alto', crop_bottom: 'Basso', crop_left: 'Sinistra', crop_right: 'Destra', crop_page: 'Pagina', crop_preset_small: 'Piccolo', crop_preset_med: 'Medio', crop_preset_large: 'Grande', crop_preset_reset: 'Reimposta',
  cropw_title: 'Ritaglia margini bianchi', cropw_sub: 'Rilevamento automatico e rimozione dei bordi bianchi.', cropw_btn: 'Ritaglia e scarica', cropw_success: 'Margini ritagliati!', cropw_hint: 'Funziona meglio con documenti scansionati', cropw_threshold: 'Sensibilità', cropw_thresh_low: 'Bassa', cropw_thresh_med: 'Media (consigliata)', cropw_thresh_high: 'Alta', cropw_padding: 'Margine di sicurezza',
  flat_title: 'Appiattisci moduli PDF', flat_sub: 'Converti i campi modulo interattivi in testo statico.', flat_btn: 'Appiattisci e scarica', flat_success: 'Modulo appiattito!', flat_hint: 'PDF con campi modulo interattivi',
  rmannot_title: 'Rimuovi annotazioni', rmannot_sub: 'Elimina commenti, evidenziazioni e annotazioni.', rmannot_btn: 'Rimuovi e scarica', rmannot_success: 'Annotazioni rimosse!', rmannot_hint: 'PDF con annotazioni',
  repair_title: 'Ripara PDF', repair_sub: 'Tenta di riparare un PDF danneggiato.', repair_btn: 'Ripara e scarica', repair_success: 'PDF riparato!', repair_hint: 'PDF corrotto o non apribile', repair_warn: 'Risultati non garantiti.', repair_what: 'Cosa fa la riparazione:', repair_step1: 'Ricrea struttura xref', repair_step2: 'Rimuove oggetti corrotti', repair_step3: 'Riscrive intestazione PDF', repair_step4: 'Ricostruisce il catalogo',
  pdfa_title: 'Converti in PDF/A', pdfa_sub: 'Crea un PDF conforme agli standard di archiviazione.', pdfa_btn: 'Converti e scarica', pdfa_success: 'Convertito in PDF/A!', pdfa_info: 'La rasterizzazione garantisce la compatibilità: tutto il testo viene convertito in immagine.', pdfa_quality: 'Qualità', pdfa_q_high: 'Alta (file più grande)', pdfa_q_med: 'Media', pdfa_q_low: 'Bassa (file più piccolo)',
  extxt_title: 'Estrai testo', extxt_sub: 'Estrai il testo di ogni pagina.', extxt_btn: 'Estrai testo', extxt_copy: 'Copia testo', extxt_success: 'Testo estratto!',
  ocr_title: 'OCR PDF', ocr_sub: 'Riconosci il testo da un PDF scansionato.', ocr_btn: 'Avvia OCR', ocr_copy: 'Copia', ocr_dl: 'Scarica .txt', ocr_success: 'OCR completato!', ocr_lang: 'Lingua', ocr_hint: 'PDF scansionato o basato su immagine', ocr_warning: 'Questo richiede pochi secondi.',
  scan_title: 'Scannerizza in PDF', scan_sub: 'Scansiona documenti con la fotocamera.', scan_btn: 'Crea PDF', scan_capture: 'Cattura', scan_start: 'Avvia fotocamera', scan_stop: 'Ferma', scan_hint: 'Abilita l\'accesso alla fotocamera nel browser.', scan_no_cam: 'Fotocamera non disponibile in questo browser.',
  thumb_title: 'Miniature PDF', thumb_sub: 'Visualizza e scarica ogni pagina come immagine.', thumb_btn: 'Genera miniature', thumb_success: 'Miniature generate!', thumb_dl_all: 'Scarica tutto come ZIP', thumb_hint: 'Visualizza le pagine come miniature',
  booklet_title: 'Stampa libretto', booklet_sub: 'Riordina le pagine per la stampa in formato libretto.', booklet_btn: 'Crea libretto', booklet_success: 'Libretto creato!', booklet_info: 'Pagine completate automaticamente al multiplo di 4',
  iblank_title: 'Inserisci pagine vuote', iblank_sub: 'Inserisci una pagina vuota prima o dopo una pagina.', iblank_btn: 'Inserisci e scarica', iblank_success: 'Pagina inserita!', iblank_pos: 'Inserisci dopo la pagina', iblank_pos_hint: '(0 = prima della prima pagina)', iblank_count: 'Numero di pagine', iblank_position: 'Posizione', iblank_before: 'Prima della pagina', iblank_after: 'Dopo la pagina',
  nup_title: 'N-up PDF', nup_sub: 'Stampa più pagine per foglio.', nup_btn: 'Crea N-up', nup_success: 'N-up creato!', nup_layout: 'Disposizione', nup_2up: '2 pagine per foglio', nup_4up: '4 pagine per foglio',
  redact_title: 'Redigi PDF', redact_sub: 'Oscura testo e immagini sensibili.', redact_btn: 'Applica e scarica', redact_success: 'Redazione applicata!', redact_hint: 'Clicca e trascina per selezionare le aree', redact_clear: 'Cancella tutto', redact_clear_page: 'Cancella questa pagina',
  html2pdf_title: 'HTML in PDF', html2pdf_sub: 'Converti codice HTML in PDF.', html2pdf_btn: 'Genera PDF', html2pdf_hint_text: 'Sono supportati stili inline e tag comuni.', html2pdf_margin: 'Margine', html2pdf_placeholder: 'Incolla il tuo codice HTML qui…', html2pdf_preview_btn: 'Anteprima', html2pdf_empty: 'Inserisci dell\'HTML prima.',
  word2pdf_title: 'Word in PDF', word2pdf_sub: 'Converti documenti Word in PDF.', word2pdf_btn: 'Converti in PDF', word2pdf_success: 'PDF creato con successo!', word2pdf_drop: 'Trascina il tuo file Word qui', word2pdf_hint: 'Supporta .docx', word2pdf_quality: 'Qualità',
  excel2pdf_title: 'Excel in PDF', excel2pdf_sub: 'Converti fogli di calcolo Excel in PDF.', excel2pdf_btn: 'Converti in PDF', excel2pdf_success: 'PDF creato!', excel2pdf_drop: 'Trascina il tuo file Excel qui', excel2pdf_hint: 'Supporta .xlsx e .xls', excel2pdf_sheet: 'Foglio', excel2pdf_all: 'Tutti i fogli',
  dp_title: 'Elimina pagine', dp_sub: 'Seleziona le pagine da eliminare.', dp_btn: 'Elimina e scarica', dp_loading: 'Caricamento…',
  il_title: 'Intercala PDF', il_sub: 'Alterna le pagine di due PDF.', il_btn: 'Intercala e scarica', il_success: 'PDF intercalato!', il_file1: 'Primo PDF', il_file2: 'Secondo PDF', il_reverse: 'Inverti secondo',
  dup_title: 'Duplica pagine', dup_sub: 'Duplica le pagine selezionate.', dup_btn: 'Duplica e scarica', dup_success: 'Pagine duplicate!', dup_select: 'Seleziona pagine', dup_select_all: 'Seleziona tutto', dup_copies: 'Copie', dup_hint: 'Seleziona le pagine da duplicare', dup_clear: 'Cancella selezione',
  pos_tl: 'Alto sinistra', pos_tc: 'Alto centro', pos_tr: 'Alto destra', pos_bl: 'Basso sinistra', pos_bc: 'Basso centro', pos_br: 'Basso destra',
  hint_pdf_multi: 'PDF con più pagine',
  btn_again: 'Ricomincia',
  footer_tools: 'Strumenti', footer_company: 'Info', footer_contact: 'Contatto', footer_faq: 'FAQ', footer_legal: 'Legale', footer_terms: 'Termini', footer_privacy: 'Privacy', footer_about: 'Chi siamo', footer_all_tools: 'Tutti gli strumenti', footer_copyright: '© 2026 FusionPDF. Gratuito e open source.', footer_tagline: 'Strumenti PDF gratuiti nel browser.',
  card_merge_title: 'Unisci PDF', card_merge_desc: 'Combina più PDF in uno.',
  card_split_title: 'Dividi PDF', card_split_desc: 'Estrai pagine o dividi il PDF.',
  card_compress_title: 'Comprimi PDF', card_compress_desc: 'Riduci la dimensione del PDF.',
  card_rotate_title: 'Ruota PDF', card_rotate_desc: 'Ruota tutte le pagine o una selezione.',
  card_reorder_title: 'Riordina pagine', card_reorder_desc: 'Trascina per riordinare le pagine.',
  card_crop_title: 'Ritaglia PDF', card_crop_desc: 'Ritaglia i margini di ogni pagina.',
  card_cropw_title: 'Ritaglia margini bianchi', card_cropw_desc: 'Rimozione automatica dei bordi bianchi.',
  card_img2pdf_title: 'Immagini in PDF', card_img2pdf_desc: 'Converti JPG, PNG o WEBP in PDF.',
  card_pdf2img_title: 'PDF in immagini', card_pdf2img_desc: 'Converti ogni pagina in PNG.',
  card_word2pdf_title: 'Word in PDF', card_word2pdf_desc: 'Converti .docx in PDF.',
  card_excel2pdf_title: 'Excel in PDF', card_excel2pdf_desc: 'Converti .xlsx in PDF.',
  card_html2pdf_title: 'HTML in PDF', card_html2pdf_desc: 'Converti codice HTML in PDF.',
  card_gray_title: 'Scala di grigi', card_grayscale_title: 'Scala di grigi', card_grayscale_desc: 'Converti in scala di grigi.',
  card_watermark_title: 'Filigrana', card_watermark_desc: 'Aggiungi una filigrana di testo.',
  card_sign_title: 'Firma PDF', card_sign_desc: 'Disegna e aggiungi la tua firma.',
  card_protect_title: 'Proteggi PDF', card_protect_desc: 'Aggiungi una password al PDF.',
  card_unlock_title: 'Sblocca PDF', card_unlock_desc: 'Rimuovi la password dal PDF.',
  card_meta_title: 'Pulisci metadati', card_meta_desc: 'Rimuovi metadati dal PDF.',
  card_pdfa_title: 'PDF/A', card_pdfa_desc: 'Crea PDF conforme agli standard.',
  card_pgnums_title: 'Numera pagine', card_pgnums_desc: 'Aggiungi numeri di pagina.',
  card_hf_title: 'Intestazione e piè', card_hf_desc: 'Aggiungi testo personalizzato.',
  card_extxt_title: 'Estrai testo', card_extxt_desc: 'Estrai il testo dal PDF.',
  card_ocr_title: 'OCR PDF', card_ocr_desc: 'Riconosci il testo da PDF scansionati.',
  card_scan_title: 'Scannerizza in PDF', card_scan_desc: 'Scansiona con la fotocamera.',
  card_repair_title: 'Ripara PDF', card_repair_desc: 'Ripara un PDF danneggiato.',
  card_reverse_title: 'Inverti pagine', card_reverse_desc: 'Inverti l\'ordine delle pagine.',
  card_resize_title: 'Ridimensiona', card_resize_desc: 'Modifica il formato delle pagine.',
  card_dp_title: 'Elimina pagine', card_dp_desc: 'Rimuovi pagine specifiche.',
  card_duppage_title: 'Duplica pagine', card_duppage_desc: 'Duplica le pagine selezionate.',
  card_il_title: 'Intercala PDF', card_il_desc: 'Alterna le pagine di due PDF.',
  card_thumb_title: 'Miniature PDF', card_thumb_desc: 'Visualizza le pagine come miniature.',
  card_flatten_title: 'Appiattisci moduli', card_flatten_desc: 'Appiattisci i campi modulo.',
  card_iblank_title: 'Inserisci pagine vuote', card_iblank_desc: 'Inserisci pagine vuote.',
  card_booklet_title: 'Stampa libretto', card_booklet_desc: 'Riordina per stampa libretto.',
  card_nup_title: 'N-up PDF', card_nup_desc: 'Più pagine per foglio.',
  card_redact_title: 'Redigi PDF', card_redact_desc: 'Oscura dati sensibili.',
  card_rmannot_title: 'Rimuovi annotazioni', card_rmannot_desc: 'Elimina commenti e annotazioni.',
};

"""

# Insert before "const LANGS"
lang = lang.replace('\nconst LANGS', IT_BLOCK + '\nconst LANGS', 1)
print('T.it added')

with open(os.path.join(DIR, 'js', 'lang.js'), 'w', encoding='utf-8') as f:
    f.write(lang)
print('lang.js saved')

# ─────────────────────────────────────────────────────────────────────────────
# 2. Update all HTML files: language selector options
# ─────────────────────────────────────────────────────────────────────────────
OLD_SELECT = (
    '      <option value="fr">FR</option>\n'
    '      <option value="en">EN</option>\n'
    '      <option value="es">ES</option>\n'
    '      <option value="de">DE</option>\n'
    '      <option value="pt">PT</option>\n'
    '    </select>'
)
NEW_SELECT = (
    '      <option value="fr">Français</option>\n'
    '      <option value="en">English</option>\n'
    '      <option value="es">Español</option>\n'
    '      <option value="de">Deutsch</option>\n'
    '      <option value="pt">Português</option>\n'
    '      <option value="it">Italiano</option>\n'
    '    </select>'
)

updated_html = 0
for fn in os.listdir(DIR):
    if not fn.endswith('.html'): continue
    fpath = os.path.join(DIR, fn)
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()
    if OLD_SELECT in html:
        html = html.replace(OLD_SELECT, NEW_SELECT, 1)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(html)
        updated_html += 1
print(f'Language selector updated in {updated_html} HTML files')

# ─────────────────────────────────────────────────────────────────────────────
# 3. Update tool count in index.html
# ─────────────────────────────────────────────────────────────────────────────
idx_path = os.path.join(DIR, 'index.html')
with open(idx_path, 'r', encoding='utf-8') as f:
    idx_html = f.read()

# Count actual tool files
non_tools = {'index.html','faq.html','contact.html','a-propos.html','mentions-legales.html','politique-confidentialite.html','cgu.html','404.html'}
tool_count = len([f for f in os.listdir(DIR) if f.endswith('.html') and f not in non_tools])

# Replace old count (28 or whatever) before stat_tools
idx_html = re.sub(
    r'<strong>(\d+)</strong><span data-t="stat_tools"',
    f'<strong>{tool_count}</strong><span data-t="stat_tools"',
    idx_html
)
with open(idx_path, 'w', encoding='utf-8') as f:
    f.write(idx_html)
print(f'Tool count updated to {tool_count} in index.html')

# ─────────────────────────────────────────────────────────────────────────────
# 4. Hide .tool-seo section for non-FR/EN via CSS
# ─────────────────────────────────────────────────────────────────────────────
css_path = os.path.join(DIR, 'css', 'style.css')
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()

SEO_HIDE_CSS = (
    '\n/* Hide EN-only SEO section when language is not FR or EN */\n'
    'html[lang="es"] .tool-seo,'
    'html[lang="de"] .tool-seo,'
    'html[lang="pt"] .tool-seo,'
    'html[lang="it"] .tool-seo{display:none}\n'
)

if 'html[lang="es"] .tool-seo' not in css:
    css += SEO_HIDE_CSS
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(css)
    print('CSS: .tool-seo hide rule added')
else:
    print('CSS: .tool-seo rule already present')

print('\nAll done.')
