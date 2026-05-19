import re, os

DIR = r"c:\Documents\pdf-tools"

# filename -> (fr_title, en_title, es_title, de_title, pt_title)
# We use the existing hardcoded English title as key, and provide all languages
TITLES = {
    'index.html':          ('Outils PDF gratuits en ligne — FusionPDF',
                            'Free Online PDF Tools — Merge, Split, Convert | FusionPDF',
                            'Herramientas PDF gratuitas en línea — FusionPDF',
                            'Kostenlose Online-PDF-Tools — FusionPDF',
                            'Ferramentas PDF online grátis — FusionPDF'),
    'merge.html':          ('Fusionner PDF gratuit — Combiner des fichiers PDF | FusionPDF',
                            'Merge PDF Free Online — Combine PDF Files | FusionPDF',
                            'Unir PDF gratis — Combinar archivos PDF | FusionPDF',
                            'PDF zusammenfügen — Kostenlos online | FusionPDF',
                            'Juntar PDF grátis — Combinar arquivos PDF | FusionPDF'),
    'split.html':          ('Diviser PDF gratuit — Extraire des pages | FusionPDF',
                            'Split PDF Free — Extract & Separate Pages Online | FusionPDF',
                            'Dividir PDF gratis — Extraer páginas | FusionPDF',
                            'PDF teilen — Seiten kostenlos extrahieren | FusionPDF',
                            'Dividir PDF grátis — Extrair páginas | FusionPDF'),
    'compress.html':       ('Compresser PDF gratuit — Réduire la taille | FusionPDF',
                            'Compress PDF Free Online — Reduce File Size | FusionPDF',
                            'Comprimir PDF gratis — Reducir tamaño | FusionPDF',
                            'PDF komprimieren — Dateigröße reduzieren | FusionPDF',
                            'Comprimir PDF grátis — Reduzir tamanho | FusionPDF'),
    'rotate.html':         ('Pivoter PDF gratuit — N\'importe quel angle | FusionPDF',
                            'Rotate PDF Pages Free Online — Any Angle | FusionPDF',
                            'Rotar PDF gratis — Cualquier ángulo | FusionPDF',
                            'PDF drehen — Jeder Winkel kostenlos | FusionPDF',
                            'Rodar PDF grátis — Qualquer ângulo | FusionPDF'),
    'watermark.html':      ('Filigrane PDF gratuit — Texte personnalisé | FusionPDF',
                            'Add Watermark to PDF Free Online | FusionPDF',
                            'Añadir marca de agua PDF gratis | FusionPDF',
                            'Wasserzeichen PDF kostenlos hinzufügen | FusionPDF',
                            'Adicionar marca d\'água PDF grátis | FusionPDF'),
    'page-numbers.html':   ('Numéroter pages PDF gratuit | FusionPDF',
                            'Add Page Numbers to PDF Free Online | FusionPDF',
                            'Añadir numeración PDF gratis | FusionPDF',
                            'Seitenzahlen PDF kostenlos hinzufügen | FusionPDF',
                            'Adicionar números de página PDF grátis | FusionPDF'),
    'crop.html':           ('Rogner PDF gratuit — Supprimer marges | FusionPDF',
                            'Crop PDF Pages Free — Remove White Margins | FusionPDF',
                            'Recortar PDF gratis — Eliminar márgenes | FusionPDF',
                            'PDF zuschneiden — Ränder entfernen | FusionPDF',
                            'Cortar PDF grátis — Remover margens | FusionPDF'),
    'resize.html':         ('Redimensionner PDF gratuit — A4, Letter | FusionPDF',
                            'Resize PDF Pages Free — A4, Letter, A3 | FusionPDF',
                            'Redimensionar PDF gratis — A4, Carta | FusionPDF',
                            'PDF-Seiten anpassen — A4, Letter | FusionPDF',
                            'Redimensionar PDF grátis — A4, Carta | FusionPDF'),
    'protect.html':        ('Protéger PDF par mot de passe gratuit | FusionPDF',
                            'Password Protect PDF Free Online | FusionPDF',
                            'Proteger PDF con contraseña gratis | FusionPDF',
                            'PDF mit Passwort schützen — kostenlos | FusionPDF',
                            'Proteger PDF com senha grátis | FusionPDF'),
    'unlock.html':         ('Déverrouiller PDF gratuit — Supprimer mot de passe | FusionPDF',
                            'Unlock PDF Free — Remove Password Online | FusionPDF',
                            'Desbloquear PDF gratis — Eliminar contraseña | FusionPDF',
                            'PDF entsperren — Passwort entfernen | FusionPDF',
                            'Desbloquear PDF grátis — Remover senha | FusionPDF'),
    'sign.html':           ('Signer PDF gratuit en ligne | FusionPDF',
                            'Sign PDF Online Free — Add Signature | FusionPDF',
                            'Firmar PDF gratis en línea | FusionPDF',
                            'PDF kostenlos online signieren | FusionPDF',
                            'Assinar PDF grátis online | FusionPDF'),
    'word-to-pdf.html':    ('Word en PDF gratuit — Convertir DOCX | FusionPDF',
                            'Word to PDF Free — Convert DOCX Online | FusionPDF',
                            'Word a PDF gratis — Convertir DOCX | FusionPDF',
                            'Word zu PDF — DOCX kostenlos konvertieren | FusionPDF',
                            'Word para PDF grátis — Converter DOCX | FusionPDF'),
    'excel-to-pdf.html':   ('Excel en PDF gratuit — Convertir XLSX | FusionPDF',
                            'Excel to PDF Free — Convert XLSX Online | FusionPDF',
                            'Excel a PDF gratis — Convertir XLSX | FusionPDF',
                            'Excel zu PDF — XLSX kostenlos konvertieren | FusionPDF',
                            'Excel para PDF grátis — Converter XLSX | FusionPDF'),
    'img-to-pdf.html':     ('Image en PDF gratuit — JPG, PNG en PDF | FusionPDF',
                            'Image to PDF Free — JPG, PNG to PDF Online | FusionPDF',
                            'Imagen a PDF gratis — JPG, PNG a PDF | FusionPDF',
                            'Bild zu PDF — JPG, PNG kostenlos | FusionPDF',
                            'Imagem para PDF grátis — JPG, PNG | FusionPDF'),
    'pdf-to-img.html':     ('PDF en image gratuit — Convertir en JPG/PNG | FusionPDF',
                            'PDF to Image Free — Convert Pages to JPG/PNG | FusionPDF',
                            'PDF a imagen gratis — Convertir a JPG/PNG | FusionPDF',
                            'PDF zu Bild — Seiten konvertieren | FusionPDF',
                            'PDF para imagem grátis — JPG/PNG | FusionPDF'),
    'html-to-pdf.html':    ('HTML en PDF gratuit — Convertir code web | FusionPDF',
                            'HTML to PDF Free — Convert Webpage Online | FusionPDF',
                            'HTML a PDF gratis — Convertir página web | FusionPDF',
                            'HTML zu PDF — Webseite konvertieren | FusionPDF',
                            'HTML para PDF grátis — Converter código | FusionPDF'),
    'extract-text.html':   ('Extraire texte PDF gratuit | FusionPDF',
                            'Extract Text from PDF Free Online | FusionPDF',
                            'Extraer texto PDF gratis | FusionPDF',
                            'Text aus PDF extrahieren — kostenlos | FusionPDF',
                            'Extrair texto de PDF grátis | FusionPDF'),
    'remove-metadata.html':('Supprimer métadonnées PDF gratuit | FusionPDF',
                            'Remove PDF Metadata Free — Erase Author & Info | FusionPDF',
                            'Eliminar metadatos PDF gratis | FusionPDF',
                            'PDF-Metadaten entfernen — kostenlos | FusionPDF',
                            'Remover metadados PDF grátis | FusionPDF'),
    'repair.html':         ('Réparer PDF corrompu gratuit | FusionPDF',
                            'Repair PDF Free Online — Fix Corrupted Files | FusionPDF',
                            'Reparar PDF gratis — Corregir archivos | FusionPDF',
                            'Beschädigte PDF reparieren — kostenlos | FusionPDF',
                            'Reparar PDF grátis — Corrigir arquivos | FusionPDF'),
    'reorder.html':        ('Réorganiser pages PDF gratuit | FusionPDF',
                            'Reorder PDF Pages Free — Drag & Drop Online | FusionPDF',
                            'Reordenar páginas PDF gratis | FusionPDF',
                            'PDF-Seiten neu anordnen — kostenlos | FusionPDF',
                            'Reorganizar páginas PDF grátis | FusionPDF'),
    'reverse.html':        ('Inverser pages PDF gratuit | FusionPDF',
                            'Reverse PDF Page Order Free Online | FusionPDF',
                            'Invertir páginas PDF gratis | FusionPDF',
                            'PDF-Seiten umkehren — kostenlos | FusionPDF',
                            'Inverter páginas PDF grátis | FusionPDF'),
    'interleave.html':     ('Alterner pages PDF gratuit | FusionPDF',
                            'Interleave PDF Pages Free — Merge Alternating | FusionPDF',
                            'Intercalar páginas PDF gratis | FusionPDF',
                            'PDF-Seiten verschachteln — kostenlos | FusionPDF',
                            'Intercalar páginas PDF grátis | FusionPDF'),
    'delete-pages.html':   ('Supprimer pages PDF gratuit | FusionPDF',
                            'Delete PDF Pages Free Online | FusionPDF',
                            'Eliminar páginas PDF gratis | FusionPDF',
                            'PDF-Seiten löschen — kostenlos | FusionPDF',
                            'Excluir páginas PDF grátis | FusionPDF'),
    'scan-to-pdf.html':    ('Scanner en PDF gratuit — Caméra | FusionPDF',
                            'Scan to PDF Free — Use Your Camera Online | FusionPDF',
                            'Escanear a PDF gratis — Con cámara | FusionPDF',
                            'Scannen zu PDF — Kamera nutzen | FusionPDF',
                            'Digitalizar para PDF grátis — Câmera | FusionPDF'),
    'header-footer.html':  ('En-tête & Pied de page PDF gratuit | FusionPDF',
                            'Add Header & Footer to PDF Free Online | FusionPDF',
                            'Encabezado y pie de página PDF gratis | FusionPDF',
                            'Kopf- & Fußzeile PDF kostenlos | FusionPDF',
                            'Cabeçalho e rodapé PDF grátis | FusionPDF'),
    'grayscale.html':      ('PDF niveaux de gris gratuit — Économiser encre | FusionPDF',
                            'PDF to Grayscale Free Online — Save Printing Ink | FusionPDF',
                            'PDF escala de grises gratis | FusionPDF',
                            'PDF in Graustufen — kostenlos | FusionPDF',
                            'PDF em escala de cinzas grátis | FusionPDF'),
    'duplicate-pages.html':('Dupliquer pages PDF gratuit | FusionPDF',
                            'Duplicate PDF Pages Free Online | FusionPDF',
                            'Duplicar páginas PDF gratis | FusionPDF',
                            'PDF-Seiten duplizieren — kostenlos | FusionPDF',
                            'Duplicar páginas PDF grátis | FusionPDF'),
    'pdfa.html':           ('Convertir PDF en PDF/A gratuit — Archivage | FusionPDF',
                            'Convert PDF to PDF/A Free Online — Archive Ready | FusionPDF',
                            'Convertir PDF a PDF/A gratis | FusionPDF',
                            'PDF zu PDF/A konvertieren — kostenlos | FusionPDF',
                            'Converter PDF para PDF/A grátis | FusionPDF'),
    'a-propos.html':       ('À propos de FusionPDF',
                            'About FusionPDF — Free & Private Online PDF Tools',
                            'Acerca de FusionPDF',
                            'Über FusionPDF',
                            'Sobre FusionPDF'),
    'faq.html':            ('FAQ — FusionPDF',
                            'FAQ — FusionPDF Free Online PDF Tools',
                            'Preguntas frecuentes — FusionPDF',
                            'FAQ — FusionPDF',
                            'Perguntas frequentes — FusionPDF'),
    'contact.html':        ('Contact — FusionPDF',
                            'Contact — FusionPDF',
                            'Contacto — FusionPDF',
                            'Kontakt — FusionPDF',
                            'Contato — FusionPDF'),
    'mentions-legales.html':('Mentions légales — FusionPDF',
                             'Legal Notice — FusionPDF',
                             'Aviso legal — FusionPDF',
                             'Impressum — FusionPDF',
                             'Aviso legal — FusionPDF'),
    'politique-confidentialite.html':('Politique de confidentialité — FusionPDF',
                                      'Privacy Policy — FusionPDF',
                                      'Política de privacidad — FusionPDF',
                                      'Datenschutz — FusionPDF',
                                      'Política de privacidade — FusionPDF'),
    'cgu.html':            ('Conditions d\'utilisation — FusionPDF',
                            'Terms of Use — FusionPDF',
                            'Términos de uso — FusionPDF',
                            'Nutzungsbedingungen — FusionPDF',
                            'Termos de uso — FusionPDF'),
}

# 1. Add data-title-key to each HTML file's <html> tag
for filename, titles in TITLES.items():
    fpath = os.path.join(DIR, filename)
    if not os.path.exists(fpath):
        continue
    # Use filename stem as key
    key = filename.replace('.html','').replace('-','_')
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    # Add data-title-key to <html> tag if not already there
    if 'data-title-key' not in content:
        content = re.sub(r'(<html[^>]*)(>)', rf'\1 data-title-key="page_title_{key}"\2', content, count=1)
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(content)

print("data-title-key added to all HTML files")

# 2. Build lang.js additions for page title keys
# We'll append a PAGE_TITLES map at the end of lang.js, before the existing const LANGS line
page_title_fr = {}
page_title_en = {}
page_title_es = {}
page_title_de = {}
page_title_pt = {}

for filename, (fr, en, es, de, pt) in TITLES.items():
    key = 'page_title_' + filename.replace('.html','').replace('-','_')
    page_title_fr[key] = fr
    page_title_en[key] = en
    page_title_es[key] = es
    page_title_de[key] = de
    page_title_pt[key] = pt

lang_path = os.path.join(DIR, 'js', 'lang.js')
with open(lang_path, 'r', encoding='utf-8') as f:
    lang = f.read()

# Build the key strings to inject into each language block
def make_entries(d):
    return ',\n    '.join(f"{k}: {repr(v)}" for k, v in d.items())

fr_entries = make_entries(page_title_fr)
en_entries = make_entries(page_title_en)
es_entries = make_entries(page_title_es)
de_entries = make_entries(page_title_de)
pt_entries = make_entries(page_title_pt)

# Inject into each language block right before the closing brace of that block
# Strategy: find "  cat_all:" in each language section and insert before it
def inject_before(content, anchor, new_lines):
    idx = content.find(anchor)
    if idx == -1:
        print(f"WARNING: anchor not found: {anchor!r}")
        return content
    return content[:idx] + new_lines + '\n    ' + content[idx:]

def make_block(entries):
    return '    ' + entries + ',\n'

# FR (inside T.fr = { ... })
lang = inject_before(lang, "    cat_all: 'Tout'", make_block(fr_entries))
# EN (inside en: { ... })
lang = inject_before(lang, "    cat_all: 'All'", make_block(en_entries))
# ES
lang = inject_before(lang, "  cat_all: 'Todo'", make_block(es_entries).replace('    ', '  '))
# DE
lang = inject_before(lang, "  cat_all: 'Alle'", make_block(de_entries).replace('    ', '  '))
# PT
lang = inject_before(lang, "  cat_all: 'Tudo'", make_block(pt_entries).replace('    ', '  '))

with open(lang_path, 'w', encoding='utf-8') as f:
    f.write(lang)
print("lang.js updated with page title keys")
