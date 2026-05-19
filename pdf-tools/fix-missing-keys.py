import re

lang_path = r"c:\Documents\pdf-tools\js\lang.js"
with open(lang_path, 'r', encoding='utf-8') as f:
    lang = f.read()

# ── Helper: insert a line AFTER the first occurrence of `anchor` ──────────────
def insert_after(text, anchor, new_line):
    idx = text.find(anchor)
    if idx == -1:
        print(f"WARNING anchor not found: {anchor!r}")
        return text
    end = text.index('\n', idx)          # end of that line
    return text[:end] + '\n' + new_line + text[end:]

# ─────────────────────────────────────────────────────────────────────────────
# 1. unlock_hint — after unlock_pass_ph in each language
# ─────────────────────────────────────────────────────────────────────────────
lang = insert_after(lang,
    "    unlock_pass: 'Mot de passe actuel', unlock_pass_ph: 'Saisir le mot de passe…',",
    "    unlock_hint: 'PDF protégé par mot de passe',")

lang = insert_after(lang,
    "    unlock_pass: 'Current password', unlock_pass_ph: 'Enter the password…',",
    "    unlock_hint: 'Password-protected PDF',")

lang = insert_after(lang,
    "  unlock_pass: 'Contraseña actual', unlock_pass_ph: 'Escribe la contraseña…',",
    "  unlock_hint: 'PDF protegido con contraseña',")

lang = insert_after(lang,
    "  unlock_pass: 'Aktuelles Passwort', unlock_pass_ph: 'Passwort eingeben…', unlock_success: 'PDF entsperrt.',",
    "  unlock_hint: 'Passwortgeschützte PDF',")

lang = insert_after(lang,
    "  unlock_pass: 'Palavra-passe atual', unlock_pass_ph: 'Introduz a palavra-passe…', unlock_success: 'PDF desbloqueado.',",
    "  unlock_hint: 'PDF protegido com senha',")

# ─────────────────────────────────────────────────────────────────────────────
# 2. btn_choose_imgs + img2pdf_types — after img2pdf_quality in each block
# ─────────────────────────────────────────────────────────────────────────────
lang = insert_after(lang,
    "    pn_custom: 'Personnalisé…', pn_custom_label: 'Format personnalisé', pn_custom_hint: '{n} = numéro de page, {total} = total pages', pn_color: 'Couleur du texte', sign_opacity: 'Opacité', html2pdf_margin: 'Marge', resize_custom: 'Personnalisé', resize_width: 'Largeur (mm)', resize_height: 'Hauteur (mm)', img2pdf_quality: 'Qualité JPEG',",
    "    btn_choose_imgs: 'Choisir des images', img2pdf_types: 'JPG, PNG, WEBP · Plusieurs fichiers',")

lang = insert_after(lang,
    "    pn_custom: 'Custom…', pn_custom_label: 'Custom format', pn_custom_hint: '{n} = page number, {total} = total pages', pn_color: 'Text color', sign_opacity: 'Opacity', html2pdf_margin: 'Margin', resize_custom: 'Custom', resize_width: 'Width (mm)', resize_height: 'Height (mm)', img2pdf_quality: 'JPEG quality',",
    "    btn_choose_imgs: 'Choose images', img2pdf_types: 'JPG, PNG, WEBP · Multiple files',")

lang = insert_after(lang,
    "    pn_custom: 'Personalizado…', pn_custom_label: 'Formato personalizado', pn_custom_hint: '{n} = número de página, {total} = total páginas', pn_color: 'Color del texto', sign_opacity: 'Opacidad', html2pdf_margin: 'Margen', resize_custom: 'Personalizado', resize_width: 'Ancho (mm)', resize_height: 'Alto (mm)', img2pdf_quality: 'Calidad JPEG', pn_success: 'Páginas numeradas.',",
    "    btn_choose_imgs: 'Elegir imágenes', img2pdf_types: 'JPG, PNG, WEBP · Varios archivos',")

lang = insert_after(lang,
    "  pn_custom: 'Benutzerdefiniert…', pn_custom_label: 'Benutzerdefiniertes Format', pn_custom_hint: '{n} = Seitenzahl, {total} = Gesamtseiten', pn_color: 'Textfarbe', sign_opacity: 'Opazität', html2pdf_margin: 'Rand', resize_custom: 'Benutzerdefiniert', resize_width: 'Breite (mm)', resize_height: 'Höhe (mm)', img2pdf_quality: 'JPEG-Qualität',",
    "  btn_choose_imgs: 'Bilder auswählen', img2pdf_types: 'JPG, PNG, WEBP · Mehrere Dateien',")

lang = insert_after(lang,
    "    pn_custom: 'Personalizado…', pn_custom_label: 'Formato personalizado', pn_custom_hint: '{n} = número de página, {total} = total de páginas', pn_color: 'Cor do texto', sign_opacity: 'Opacidade', html2pdf_margin: 'Margem', resize_custom: 'Personalizado', resize_width: 'Largura (mm)', resize_height: 'Altura (mm)', img2pdf_quality: 'Qualidade JPEG', word2pdf_btn: 'Converter para PDF',",
    "    btn_choose_imgs: 'Escolher imagens', img2pdf_types: 'JPG, PNG, WEBP · Vários ficheiros',")

# ─────────────────────────────────────────────────────────────────────────────
# 3. pn_success (missing in FR and EN) + pn_color_black/blue/gray (all langs)
#    Insert after pn_btn line in each language block
# ─────────────────────────────────────────────────────────────────────────────
lang = insert_after(lang,
    "    pn_btn: 'Numéroter et télécharger',",
    "    pn_success: 'Pages numérotées !', pn_color_black: 'Noir', pn_color_blue: 'Bleu', pn_color_gray: 'Gris',")

lang = insert_after(lang,
    "    pn_btn: 'Number & download',",
    "    pn_success: 'Pages numbered!', pn_color_black: 'Black', pn_color_blue: 'Blue', pn_color_gray: 'Gray',")

lang = insert_after(lang,
    "  pn_btn: 'Numerar y descargar',",
    "  pn_color_black: 'Negro', pn_color_blue: 'Azul', pn_color_gray: 'Gris',")

lang = insert_after(lang,
    "  pn_btn: 'Nummerieren & herunterladen',",
    "  pn_success: 'Seiten nummeriert.', pn_color_black: 'Schwarz', pn_color_blue: 'Blau', pn_color_gray: 'Grau',")

lang = insert_after(lang,
    "  pn_btn: 'Numerar e descarregar',",
    "  pn_color_black: 'Preto', pn_color_blue: 'Azul', pn_color_gray: 'Cinza',")

# ─────────────────────────────────────────────────────────────────────────────
# 4. All dup_* keys — insert before cat_all in each language block
# ─────────────────────────────────────────────────────────────────────────────
dup_fr = ("    dup_title: 'Dupliquer des pages', dup_sub: 'Cliquez les pages à dupliquer, choisissez le nombre de copies et générez le PDF.',\n"
          "    dup_select: 'Sélectionnez les pages à dupliquer', dup_hint: 'Cliquez pour sélectionner/désélectionner. Les copies sont insérées juste après chaque page originale.',\n"
          "    dup_copies: 'Nombre de copies :', dup_select_all: 'Tout sélectionner', dup_clear: 'Tout désélectionner',\n"
          "    dup_btn: 'Dupliquer et télécharger', dup_success: 'Pages dupliquées !',")

dup_en = ("    dup_title: 'Duplicate pages', dup_sub: 'Click pages to duplicate, choose the number of copies, and generate the PDF.',\n"
          "    dup_select: 'Select pages to duplicate', dup_hint: 'Click to select/deselect. Copies are inserted right after each original page.',\n"
          "    dup_copies: 'Number of copies:', dup_select_all: 'Select all', dup_clear: 'Deselect all',\n"
          "    dup_btn: 'Duplicate & download', dup_success: 'Pages duplicated!',")

dup_es = ("  dup_title: 'Duplicar páginas', dup_sub: 'Haz clic en las páginas a duplicar, elige el número de copias y genera el PDF.',\n"
          "  dup_select: 'Selecciona las páginas a duplicar', dup_hint: 'Haz clic para seleccionar/deseleccionar. Las copias se insertan justo después de cada página original.',\n"
          "  dup_copies: 'Número de copias:', dup_select_all: 'Seleccionar todo', dup_clear: 'Deseleccionar todo',\n"
          "  dup_btn: 'Duplicar y descargar', dup_success: '¡Páginas duplicadas!',")

dup_de = ("  dup_title: 'Seiten duplizieren', dup_sub: 'Klicke auf die zu duplizierenden Seiten, wähle die Anzahl der Kopien und erstelle das PDF.',\n"
          "  dup_select: 'Seiten zum Duplizieren auswählen', dup_hint: 'Klicken zum Auswählen/Abwählen. Kopien werden direkt nach jeder Originalseite eingefügt.',\n"
          "  dup_copies: 'Anzahl Kopien:', dup_select_all: 'Alle auswählen', dup_clear: 'Alle abwählen',\n"
          "  dup_btn: 'Duplizieren & herunterladen', dup_success: 'Seiten dupliziert!',")

dup_pt = ("  dup_title: 'Duplicar páginas', dup_sub: 'Clica nas páginas a duplicar, escolhe o número de cópias e gera o PDF.',\n"
          "  dup_select: 'Seleciona as páginas a duplicar', dup_hint: 'Clica para selecionar/desselecionar. As cópias são inseridas logo após cada página original.',\n"
          "  dup_copies: 'Número de cópias:', dup_select_all: 'Selecionar tudo', dup_clear: 'Desselecionar tudo',\n"
          "  dup_btn: 'Duplicar e descarregar', dup_success: 'Páginas duplicadas!',")

# Insert before cat_all in each language block
lang = lang.replace(
    "        cat_all: 'Tout',",
    dup_fr + "\n        cat_all: 'Tout',", 1)

lang = lang.replace(
    "        cat_all: 'All',",
    dup_en + "\n        cat_all: 'All',", 1)

lang = lang.replace(
    "      cat_all: 'Todo',",
    dup_es + "\n      cat_all: 'Todo',", 1)

lang = lang.replace(
    "      cat_all: 'Alle',",
    dup_de + "\n      cat_all: 'Alle',", 1)

lang = lang.replace(
    "      cat_all: 'Tudo',",
    dup_pt + "\n      cat_all: 'Tudo',", 1)

with open(lang_path, 'w', encoding='utf-8') as f:
    f.write(lang)

print("All missing keys injected into lang.js")
