#!/usr/bin/env python3
# generate-faq.py — generates js/faq.js + patches all tool HTML files
import json, re, os, glob

# ── Generic questions (3 per lang) ──────────────────────────────────────────
GENERIC = {
  'fr': [
    ("Mes fichiers sont-ils en sécurité ?", "Oui — FusionPDF traite tout localement dans votre navigateur. Vos fichiers ne quittent jamais votre appareil et ne sont jamais envoyés à un serveur."),
    ("FusionPDF est-il gratuit ?", "Oui, tous les outils sont entièrement gratuits, sans inscription, sans abonnement et sans limite d'utilisation."),
    ("Quels navigateurs sont supportés ?", "FusionPDF fonctionne sur tous les navigateurs modernes : Chrome, Firefox, Safari et Edge. Aucune installation requise."),
  ],
  'en': [
    ("Are my files safe?", "Yes — FusionPDF processes everything locally in your browser. Your files never leave your device and are never sent to any server."),
    ("Is FusionPDF free?", "Yes, all tools are completely free — no sign-up, no subscription, no usage limits."),
    ("Which browsers are supported?", "FusionPDF works in all modern browsers: Chrome, Firefox, Safari and Edge. No installation required."),
  ],
  'es': [
    ("¿Son seguros mis archivos?", "Sí — FusionPDF procesa todo localmente en tu navegador. Tus archivos nunca salen de tu dispositivo y no se envían a ningún servidor."),
    ("¿FusionPDF es gratuito?", "Sí, todas las herramientas son completamente gratuitas: sin registro, sin suscripción y sin límite de uso."),
    ("¿Qué navegadores son compatibles?", "FusionPDF funciona en todos los navegadores modernos: Chrome, Firefox, Safari y Edge. No se requiere instalación."),
  ],
  'de': [
    ("Sind meine Dateien sicher?", "Ja — FusionPDF verarbeitet alles lokal in Ihrem Browser. Ihre Dateien verlassen niemals Ihr Gerät und werden nie an einen Server gesendet."),
    ("Ist FusionPDF kostenlos?", "Ja, alle Tools sind völlig kostenlos — keine Registrierung, kein Abonnement, keine Nutzungsbeschränkungen."),
    ("Welche Browser werden unterstützt?", "FusionPDF funktioniert in allen modernen Browsern: Chrome, Firefox, Safari und Edge. Keine Installation erforderlich."),
  ],
  'pt': [
    ("Os meus ficheiros estão seguros?", "Sim — o FusionPDF processa tudo localmente no seu navegador. Os seus ficheiros nunca saem do dispositivo e nunca são enviados a nenhum servidor."),
    ("O FusionPDF é gratuito?", "Sim, todas as ferramentas são completamente gratuitas — sem registo, sem subscrição e sem limites de utilização."),
    ("Quais navegadores são suportados?", "O FusionPDF funciona em todos os navegadores modernos: Chrome, Firefox, Safari e Edge. Não é necessária qualquer instalação."),
  ],
  'it': [
    ("I miei file sono al sicuro?", "Sì — FusionPDF elabora tutto localmente nel tuo browser. I tuoi file non lasciano mai il tuo dispositivo e non vengono mai inviati a nessun server."),
    ("FusionPDF è gratuito?", "Sì, tutti gli strumenti sono completamente gratuiti — senza registrazione, senza abbonamento e senza limiti di utilizzo."),
    ("Quali browser sono supportati?", "FusionPDF funziona su tutti i browser moderni: Chrome, Firefox, Safari ed Edge. Non è richiesta alcuna installazione."),
  ],
}

# ── Tool-specific questions (2 per tool per lang) ───────────────────────────
# Format: tool_id → lang → [(q, a), (q, a)]
TOOLS = {
  'merge': {
    'fr': [("Puis-je fusionner des PDF protégés par mot de passe ?", "Pas directement. Déverrouillez-les d'abord avec notre outil Déverrouiller PDF, puis fusionnez-les."), ("L'ordre des pages est-il préservé lors de la fusion ?", "Oui — chaque PDF est inséré dans l'ordre que vous définissez par glisser-déposer. Les pages de chaque fichier restent dans leur ordre original.")],
    'en': [("Can I merge password-protected PDFs?", "Not directly. Unlock them first with our PDF Unlock tool, then merge them."), ("Is the page order preserved when merging?", "Yes — each PDF is inserted in the order you set by drag-and-drop. Pages within each file keep their original order.")],
    'es': [("¿Puedo fusionar PDF protegidos con contraseña?", "No directamente. Primero desbloquéalos con nuestra herramienta Desbloquear PDF y luego fusiónalos."), ("¿Se conserva el orden de las páginas al fusionar?", "Sí — cada PDF se inserta en el orden que estableces arrastrando. Las páginas dentro de cada archivo mantienen su orden original.")],
    'de': [("Kann ich passwortgeschützte PDFs zusammenführen?", "Nicht direkt. Entsperren Sie diese zuerst mit unserem PDF-Entsperren-Tool und führen Sie sie dann zusammen."), ("Wird die Seitenreihenfolge beim Zusammenführen beibehalten?", "Ja — jedes PDF wird in der von Ihnen per Drag-and-Drop festgelegten Reihenfolge eingefügt.")],
    'pt': [("Posso fundir PDFs protegidos por palavra-passe?", "Não diretamente. Desbloqueie-os primeiro com a nossa ferramenta Desbloquear PDF e depois funda-os."), ("A ordem das páginas é preservada ao fundir?", "Sim — cada PDF é inserido na ordem que definir por arrastar. As páginas de cada ficheiro mantêm a sua ordem original.")],
    'it': [("Posso unire PDF protetti da password?", "Non direttamente. Sbloccali prima con il nostro strumento Sblocca PDF e poi uniscili."), ("L'ordine delle pagine viene preservato durante l'unione?", "Sì — ogni PDF viene inserito nell'ordine che imposti con il trascinamento. Le pagine di ciascun file mantengono il loro ordine originale.")],
  },
  'split': {
    'fr': [("Puis-je diviser un PDF en pages individuelles ?", "Oui — choisissez l'option 'Une page par fichier' pour exporter chaque page comme un PDF séparé."), ("La division d'un PDF réduit-elle la qualité ?", "Non. La division copie les pages sans les ré-encoder, la qualité d'origine est préservée intégralement.")],
    'en': [("Can I split a PDF into individual pages?", "Yes — choose the 'One page per file' option to export each page as a separate PDF."), ("Does splitting a PDF reduce quality?", "No. Splitting copies pages without re-encoding them, so the original quality is fully preserved.")],
    'es': [("¿Puedo dividir un PDF en páginas individuales?", "Sí — elige la opción 'Una página por archivo' para exportar cada página como un PDF separado."), ("¿Dividir un PDF reduce la calidad?", "No. La división copia las páginas sin recodificarlas, por lo que la calidad original se preserva completamente.")],
    'de': [("Kann ich ein PDF in einzelne Seiten aufteilen?", "Ja — wählen Sie die Option 'Eine Seite pro Datei', um jede Seite als separates PDF zu exportieren."), ("Verringert das Aufteilen eines PDFs die Qualität?", "Nein. Beim Aufteilen werden Seiten ohne Neukodierung kopiert, die Originalqualität bleibt vollständig erhalten.")],
    'pt': [("Posso dividir um PDF em páginas individuais?", "Sim — escolha a opção 'Uma página por ficheiro' para exportar cada página como um PDF separado."), ("Dividir um PDF reduz a qualidade?", "Não. A divisão copia as páginas sem as recodificar, preservando a qualidade original na totalidade.")],
    'it': [("Posso dividere un PDF in singole pagine?", "Sì — scegli l'opzione 'Una pagina per file' per esportare ogni pagina come PDF separato."), ("La divisione di un PDF riduce la qualità?", "No. La divisione copia le pagine senza rielaborarle, quindi la qualità originale è completamente preservata.")],
  },
  'rotate': {
    'fr': [("Puis-je pivoter uniquement certaines pages ?", "Oui — entrez les numéros de pages spécifiques (ex : 1, 3-5) pour ne pivoter que celles-là."), ("La rotation est-elle permanente ?", "Oui, la rotation est intégrée au PDF téléchargé. L'original sur votre appareil n'est pas modifié.")],
    'en': [("Can I rotate only specific pages?", "Yes — enter specific page numbers (e.g. 1, 3-5) to rotate only those pages."), ("Is the rotation permanent?", "Yes, the rotation is embedded in the downloaded PDF. Your original file on your device is not modified.")],
    'es': [("¿Puedo rotar solo páginas específicas?", "Sí — introduce números de página específicos (p. ej. 1, 3-5) para rotar solo esas páginas."), ("¿La rotación es permanente?", "Sí, la rotación queda integrada en el PDF descargado. El archivo original en tu dispositivo no se modifica.")],
    'de': [("Kann ich nur bestimmte Seiten drehen?", "Ja — geben Sie bestimmte Seitennummern ein (z. B. 1, 3-5), um nur diese Seiten zu drehen."), ("Ist die Drehung dauerhaft?", "Ja, die Drehung wird in das heruntergeladene PDF eingebettet. Ihre Originaldatei auf dem Gerät bleibt unverändert.")],
    'pt': [("Posso rodar apenas páginas específicas?", "Sim — insira números de página específicos (ex: 1, 3-5) para rodar apenas essas páginas."), ("A rotação é permanente?", "Sim, a rotação fica incorporada no PDF transferido. O ficheiro original no seu dispositivo não é modificado.")],
    'it': [("Posso ruotare solo pagine specifiche?", "Sì — inserisci numeri di pagina specifici (es. 1, 3-5) per ruotare solo quelle pagine."), ("La rotazione è permanente?", "Sì, la rotazione è incorporata nel PDF scaricato. Il file originale sul tuo dispositivo non viene modificato.")],
  },
  'img-to-pdf': {
    'fr': [("Quels formats d'image sont acceptés ?", "JPG, PNG et WEBP sont supportés. Vous pouvez importer plusieurs images à la fois pour créer un PDF multi-pages."), ("Puis-je choisir l'ordre des images dans le PDF ?", "Oui — réorganisez les images par glisser-déposer avant de générer le PDF.")],
    'en': [("Which image formats are supported?", "JPG, PNG and WEBP are supported. You can import multiple images at once to create a multi-page PDF."), ("Can I choose the order of images in the PDF?", "Yes — rearrange images by drag-and-drop before generating the PDF.")],
    'es': [("¿Qué formatos de imagen se admiten?", "Se admiten JPG, PNG y WEBP. Puedes importar varias imágenes a la vez para crear un PDF de varias páginas."), ("¿Puedo elegir el orden de las imágenes en el PDF?", "Sí — reorganiza las imágenes arrastrando antes de generar el PDF.")],
    'de': [("Welche Bildformate werden unterstützt?", "JPG, PNG und WEBP werden unterstützt. Sie können mehrere Bilder auf einmal importieren, um ein mehrseitiges PDF zu erstellen."), ("Kann ich die Reihenfolge der Bilder im PDF wählen?", "Ja — ordnen Sie Bilder per Drag-and-Drop neu an, bevor Sie das PDF erstellen.")],
    'pt': [("Quais formatos de imagem são suportados?", "JPG, PNG e WEBP são suportados. Pode importar várias imagens de uma vez para criar um PDF de várias páginas."), ("Posso escolher a ordem das imagens no PDF?", "Sim — reorganize as imagens por arrastar antes de gerar o PDF.")],
    'it': [("Quali formati di immagine sono supportati?", "JPG, PNG e WEBP sono supportati. Puoi importare più immagini contemporaneamente per creare un PDF multipagina."), ("Posso scegliere l'ordine delle immagini nel PDF?", "Sì — riorganizza le immagini tramite trascinamento prima di generare il PDF.")],
  },
  'pdf-to-img': {
    'fr': [("Quelle est la résolution des images exportées ?", "Les pages sont exportées en PNG haute résolution (150 DPI par défaut). La résolution est suffisante pour la plupart des usages."), ("Puis-je exporter uniquement certaines pages ?", "Toutes les pages sont exportées. Pour n'extraire que certaines pages, divisez d'abord le PDF avec l'outil Diviser PDF.")],
    'en': [("What resolution are the exported images?", "Pages are exported as high-resolution PNGs (150 DPI by default), sufficient for most uses."), ("Can I export only specific pages?", "All pages are exported. To extract only certain pages, split the PDF first using the Split PDF tool.")],
    'es': [("¿Qué resolución tienen las imágenes exportadas?", "Las páginas se exportan como PNG de alta resolución (150 DPI por defecto), suficiente para la mayoría de los usos."), ("¿Puedo exportar solo páginas específicas?", "Se exportan todas las páginas. Para extraer solo algunas, divide primero el PDF con la herramienta Dividir PDF.")],
    'de': [("Welche Auflösung haben die exportierten Bilder?", "Seiten werden als hochauflösende PNGs (standardmäßig 150 DPI) exportiert, ausreichend für die meisten Anwendungen."), ("Kann ich nur bestimmte Seiten exportieren?", "Alle Seiten werden exportiert. Um nur bestimmte Seiten zu extrahieren, teilen Sie das PDF zuerst mit dem PDF-Teilen-Tool auf.")],
    'pt': [("Qual é a resolução das imagens exportadas?", "As páginas são exportadas como PNGs de alta resolução (150 DPI por padrão), suficiente para a maioria dos usos."), ("Posso exportar apenas páginas específicas?", "Todas as páginas são exportadas. Para extrair apenas algumas, divida primeiro o PDF com a ferramenta Dividir PDF.")],
    'it': [("Qual è la risoluzione delle immagini esportate?", "Le pagine vengono esportate come PNG ad alta risoluzione (150 DPI per impostazione predefinita), sufficiente per la maggior parte degli usi."), ("Posso esportare solo pagine specifiche?", "Vengono esportate tutte le pagine. Per estrarre solo alcune pagine, dividi prima il PDF con lo strumento Dividi PDF.")],
  },
  'reorder': {
    'fr': [("Puis-je supprimer des pages en réorganisant ?", "Oui — cliquez sur l'icône corbeille sur une miniature pour la supprimer avant de télécharger le PDF réorganisé."), ("Combien de pages puis-je réorganiser ?", "Il n'y a pas de limite. Des PDF très volumineux peuvent prendre quelques secondes à charger, tout s'effectue dans votre navigateur.")],
    'en': [("Can I delete pages while reordering?", "Yes — click the trash icon on a thumbnail to remove it before downloading the reordered PDF."), ("How many pages can I reorder?", "There is no limit. Very large PDFs may take a few seconds to load, but everything runs in your browser.")],
    'es': [("¿Puedo eliminar páginas al reordenar?", "Sí — haz clic en el icono de papelera de una miniatura para eliminarla antes de descargar el PDF reordenado."), ("¿Cuántas páginas puedo reordenar?", "No hay límite. Los PDFs muy grandes pueden tardar unos segundos en cargarse, todo se ejecuta en tu navegador.")],
    'de': [("Kann ich Seiten beim Neuanordnen löschen?", "Ja — klicken Sie auf das Papierkorb-Symbol einer Miniaturansicht, um sie zu entfernen, bevor Sie das neu angeordnete PDF herunterladen."), ("Wie viele Seiten kann ich neu anordnen?", "Es gibt keine Begrenzung. Sehr große PDFs können einige Sekunden zum Laden benötigen, aber alles läuft in Ihrem Browser.")],
    'pt': [("Posso eliminar páginas ao reordenar?", "Sim — clique no ícone da lixeira numa miniatura para a remover antes de transferir o PDF reordenado."), ("Quantas páginas posso reordenar?", "Não há limite. PDFs muito grandes podem demorar alguns segundos a carregar, mas tudo funciona no seu navegador.")],
    'it': [("Posso eliminare pagine durante il riordino?", "Sì — fai clic sull'icona del cestino su una miniatura per rimuoverla prima di scaricare il PDF riordinato."), ("Quante pagine posso riordinare?", "Non c'è limite. I PDF molto grandi possono richiedere qualche secondo per caricarsi, ma tutto viene eseguito nel browser.")],
  },
  'watermark': {
    'fr': [("Puis-je personnaliser la police et la couleur du filigrane ?", "Oui — vous pouvez choisir la couleur, la taille et l'opacité du texte en filigrane avant de l'appliquer."), ("Le filigrane sera-t-il supprimable ?", "Un filigrane appliqué avec FusionPDF est intégré directement dans les pages. Il ne peut pas être retiré simplement sans logiciel spécialisé.")],
    'en': [("Can I customize the font and color of the watermark?", "Yes — you can choose the color, size and opacity of the watermark text before applying it."), ("Will the watermark be removable?", "A watermark applied with FusionPDF is embedded directly into the pages. It cannot easily be removed without specialized software.")],
    'es': [("¿Puedo personalizar la fuente y el color de la marca de agua?", "Sí — puedes elegir el color, el tamaño y la opacidad del texto de la marca de agua antes de aplicarlo."), ("¿Se podrá eliminar la marca de agua?", "Una marca de agua aplicada con FusionPDF está integrada directamente en las páginas. No puede eliminarse fácilmente sin software especializado.")],
    'de': [("Kann ich Schriftart und Farbe des Wasserzeichens anpassen?", "Ja — Sie können Farbe, Größe und Deckkraft des Wasserzeichentexts vor der Anwendung wählen."), ("Kann das Wasserzeichen entfernt werden?", "Ein mit FusionPDF angebrachtes Wasserzeichen wird direkt in die Seiten eingebettet. Es kann ohne Spezialsoftware nicht einfach entfernt werden.")],
    'pt': [("Posso personalizar a fonte e a cor da marca de água?", "Sim — pode escolher a cor, o tamanho e a opacidade do texto da marca de água antes de a aplicar."), ("A marca de água poderá ser removida?", "Uma marca de água aplicada com o FusionPDF fica diretamente incorporada nas páginas. Não pode ser removida facilmente sem software especializado.")],
    'it': [("Posso personalizzare il carattere e il colore della filigrana?", "Sì — puoi scegliere il colore, la dimensione e l'opacità del testo della filigrana prima di applicarla."), ("La filigrana sarà rimovibile?", "Una filigrana applicata con FusionPDF è incorporata direttamente nelle pagine. Non può essere rimossa facilmente senza software specializzato.")],
  },
  'page-numbers': {
    'fr': [("Puis-je choisir le numéro de départ ?", "Oui — définissez le numéro de la première page et FusionPDF numérote la suite automatiquement."), ("Puis-je appliquer des numéros uniquement sur certaines pages ?", "Oui — spécifiez une plage de pages pour ne numéroter qu'une partie du document.")],
    'en': [("Can I choose the starting page number?", "Yes — set the number for the first page and FusionPDF numbers the rest automatically."), ("Can I apply numbers only to specific pages?", "Yes — specify a page range to number only part of the document.")],
    'es': [("¿Puedo elegir el número de página inicial?", "Sí — establece el número de la primera página y FusionPDF numera el resto automáticamente."), ("¿Puedo aplicar números solo a páginas específicas?", "Sí — especifica un rango de páginas para numerar solo una parte del documento.")],
    'de': [("Kann ich die Startseitennummer wählen?", "Ja — legen Sie die Nummer der ersten Seite fest und FusionPDF nummeriert den Rest automatisch."), ("Kann ich Nummern nur auf bestimmte Seiten anwenden?", "Ja — geben Sie einen Seitenbereich an, um nur einen Teil des Dokuments zu nummerieren.")],
    'pt': [("Posso escolher o número de página inicial?", "Sim — defina o número da primeira página e o FusionPDF numera o resto automaticamente."), ("Posso aplicar números apenas em páginas específicas?", "Sim — especifique um intervalo de páginas para numerar apenas uma parte do documento.")],
    'it': [("Posso scegliere il numero di pagina iniziale?", "Sì — imposta il numero della prima pagina e FusionPDF numera il resto automaticamente."), ("Posso applicare i numeri solo a pagine specifiche?", "Sì — specifica un intervallo di pagine per numerare solo una parte del documento.")],
  },
  'word-to-pdf': {
    'fr': [("La mise en forme Word est-elle préservée dans le PDF ?", "Oui — la conversion préserve les polices, les tableaux, les images et la mise en page générale du document Word."), ("Quels formats Word sont acceptés ?", "Le format .docx (Word 2007 et ultérieur) est entièrement supporté. Les anciens fichiers .doc peuvent aussi fonctionner.")],
    'en': [("Is Word formatting preserved in the PDF?", "Yes — the conversion preserves fonts, tables, images and the overall layout of the Word document."), ("Which Word formats are supported?", "The .docx format (Word 2007 and later) is fully supported. Older .doc files may also work.")],
    'es': [("¿Se preserva el formato de Word en el PDF?", "Sí — la conversión preserva fuentes, tablas, imágenes y el diseño general del documento Word."), ("¿Qué formatos de Word son compatibles?", "El formato .docx (Word 2007 y posterior) es totalmente compatible. Los archivos .doc más antiguos también pueden funcionar.")],
    'de': [("Wird die Word-Formatierung im PDF beibehalten?", "Ja — die Konvertierung bewahrt Schriftarten, Tabellen, Bilder und das allgemeine Layout des Word-Dokuments."), ("Welche Word-Formate werden unterstützt?", "Das .docx-Format (Word 2007 und später) wird vollständig unterstützt. Ältere .doc-Dateien können ebenfalls funktionieren.")],
    'pt': [("A formatação Word é preservada no PDF?", "Sim — a conversão preserva tipos de letra, tabelas, imagens e o layout geral do documento Word."), ("Que formatos Word são suportados?", "O formato .docx (Word 2007 e posterior) é totalmente suportado. Ficheiros .doc mais antigos também podem funcionar.")],
    'it': [("La formattazione Word viene preservata nel PDF?", "Sì — la conversione preserva caratteri, tabelle, immagini e il layout generale del documento Word."), ("Quali formati Word sono supportati?", "Il formato .docx (Word 2007 e versioni successive) è completamente supportato. I vecchi file .doc potrebbero funzionare anch'essi.")],
  },
  'excel-to-pdf': {
    'fr': [("Les formules Excel sont-elles préservées dans le PDF ?", "Non — le PDF est une capture visuelle de la feuille. Les formules ne sont pas exportées, seuls les résultats calculés sont visibles."), ("Quels formats Excel sont acceptés ?", "Le format .xlsx (Excel 2007 et ultérieur) est supporté. Les fichiers .xls plus anciens peuvent aussi fonctionner.")],
    'en': [("Are Excel formulas preserved in the PDF?", "No — the PDF is a visual snapshot of the sheet. Formulas are not exported; only the calculated results are visible."), ("Which Excel formats are supported?", "The .xlsx format (Excel 2007 and later) is supported. Older .xls files may also work.")],
    'es': [("¿Las fórmulas de Excel se conservan en el PDF?", "No — el PDF es una captura visual de la hoja. Las fórmulas no se exportan; solo los resultados calculados son visibles."), ("¿Qué formatos de Excel son compatibles?", "El formato .xlsx (Excel 2007 y posterior) es compatible. Los archivos .xls más antiguos también pueden funcionar.")],
    'de': [("Werden Excel-Formeln im PDF beibehalten?", "Nein — das PDF ist eine visuelle Momentaufnahme des Blatts. Formeln werden nicht exportiert; nur die berechneten Ergebnisse sind sichtbar."), ("Welche Excel-Formate werden unterstützt?", "Das .xlsx-Format (Excel 2007 und später) wird unterstützt. Ältere .xls-Dateien können ebenfalls funktionieren.")],
    'pt': [("As fórmulas Excel são preservadas no PDF?", "Não — o PDF é uma captura visual da folha. As fórmulas não são exportadas; apenas os resultados calculados são visíveis."), ("Que formatos Excel são suportados?", "O formato .xlsx (Excel 2007 e posterior) é suportado. Ficheiros .xls mais antigos também podem funcionar.")],
    'it': [("Le formule Excel vengono preservate nel PDF?", "No — il PDF è un'istantanea visiva del foglio. Le formule non vengono esportate; sono visibili solo i risultati calcolati."), ("Quali formati Excel sono supportati?", "Il formato .xlsx (Excel 2007 e versioni successive) è supportato. I vecchi file .xls potrebbero funzionare anch'essi.")],
  },
  'compress': {
    'fr': [("De combien puis-je réduire la taille d'un PDF ?", "Cela dépend du contenu. Les PDF avec beaucoup d'images peuvent être réduits de 50 à 80%. Les PDF de texte pur sont peu compressibles."), ("La compression affecte-t-elle le texte ?", "Non — seules les images sont recompressées en JPEG. Le texte et les graphiques vectoriels ne sont pas touchés.")],
    'en': [("How much can I reduce a PDF's file size?", "It depends on the content. PDFs with many images can be reduced by 50–80%. Text-only PDFs are less compressible."), ("Does compression affect text?", "No — only images are re-compressed as JPEG. Text and vector graphics are not affected.")],
    'es': [("¿Cuánto puedo reducir el tamaño de un PDF?", "Depende del contenido. Los PDFs con muchas imágenes pueden reducirse entre un 50-80%. Los PDFs de solo texto son menos comprimibles."), ("¿La compresión afecta al texto?", "No — solo las imágenes se recomprimen como JPEG. El texto y los gráficos vectoriales no se ven afectados.")],
    'de': [("Um wie viel kann ich die Dateigröße eines PDFs reduzieren?", "Das hängt vom Inhalt ab. PDFs mit vielen Bildern können um 50–80% reduziert werden. Reine Textdokumente sind weniger komprimierbar."), ("Beeinflusst die Komprimierung Text?", "Nein — nur Bilder werden als JPEG neu komprimiert. Text und Vektorgrafiken sind nicht betroffen.")],
    'pt': [("Em quanto posso reduzir o tamanho de um PDF?", "Depende do conteúdo. PDFs com muitas imagens podem ser reduzidos em 50-80%. PDFs de texto puro são menos compressíveis."), ("A compressão afeta o texto?", "Não — apenas as imagens são recomprimidas como JPEG. O texto e os gráficos vetoriais não são afetados.")],
    'it': [("Di quanto posso ridurre le dimensioni di un PDF?", "Dipende dal contenuto. I PDF con molte immagini possono essere ridotti del 50-80%. I PDF di solo testo sono meno comprimibili."), ("La compressione influisce sul testo?", "No — solo le immagini vengono ricompresse come JPEG. Il testo e la grafica vettoriale non vengono modificati.")],
  },
  'unlock': {
    'fr': [("Quel type de protection peut être supprimé ?", "FusionPDF supprime les restrictions d'édition et d'impression. Si le PDF nécessite un mot de passe pour s'ouvrir, vous devez d'abord connaître ce mot de passe."), ("Est-il légal de déverrouiller un PDF ?", "Oui, si vous êtes le propriétaire du document ou si vous avez l'autorisation d'y accéder. Ne déverrouillez jamais un document sans y être autorisé.")],
    'en': [("What type of protection can be removed?", "FusionPDF removes editing and printing restrictions. If the PDF requires a password to open, you must know that password first."), ("Is it legal to unlock a PDF?", "Yes, if you own the document or have permission to access it. Never unlock a document you are not authorized to access.")],
    'es': [("¿Qué tipo de protección se puede eliminar?", "FusionPDF elimina las restricciones de edición e impresión. Si el PDF requiere una contraseña para abrirse, debes conocer esa contraseña primero."), ("¿Es legal desbloquear un PDF?", "Sí, si eres el propietario del documento o tienes permiso para acceder a él. Nunca desbloquees un documento sin autorización.")],
    'de': [("Welche Art von Schutz kann entfernt werden?", "FusionPDF entfernt Bearbeitungs- und Druckbeschränkungen. Wenn das PDF ein Passwort zum Öffnen benötigt, müssen Sie dieses zuerst kennen."), ("Ist es legal, ein PDF zu entsperren?", "Ja, wenn Sie der Eigentümer des Dokuments sind oder die Erlaubnis haben, darauf zuzugreifen. Entsperren Sie niemals ein Dokument ohne Autorisierung.")],
    'pt': [("Que tipo de proteção pode ser removida?", "O FusionPDF remove restrições de edição e impressão. Se o PDF precisar de palavra-passe para abrir, terá de a conhecer primeiro."), ("É legal desbloquear um PDF?", "Sim, se for o proprietário do documento ou tiver permissão para aceder. Nunca desbloqueie um documento sem autorização.")],
    'it': [("Che tipo di protezione può essere rimossa?", "FusionPDF rimuove le restrizioni di modifica e stampa. Se il PDF richiede una password per aprirsi, devi prima conoscere quella password."), ("È legale sbloccare un PDF?", "Sì, se sei il proprietario del documento o hai il permesso di accedervi. Non sbloccare mai un documento senza autorizzazione.")],
  },
  'protect': {
    'fr': [("Quel type de protection est appliqué ?", "Un mot de passe d'ouverture (user password) est ajouté au PDF avec un chiffrement AES-128. Le document ne peut pas être ouvert sans ce mot de passe."), ("Puis-je définir des restrictions d'édition séparément ?", "Actuellement, FusionPDF applique un mot de passe d'ouverture complet. Des restrictions d'édition seules sans mot de passe d'ouverture ne sont pas disponibles.")],
    'en': [("What type of protection is applied?", "An open password (user password) is added to the PDF with AES-128 encryption. The document cannot be opened without this password."), ("Can I set editing restrictions separately?", "Currently, FusionPDF applies a full open password. Editing-only restrictions without an open password are not available.")],
    'es': [("¿Qué tipo de protección se aplica?", "Se añade una contraseña de apertura (contraseña de usuario) al PDF con cifrado AES-128. El documento no puede abrirse sin esta contraseña."), ("¿Puedo establecer restricciones de edición por separado?", "Actualmente, FusionPDF aplica una contraseña de apertura completa. Las restricciones solo de edición sin contraseña de apertura no están disponibles.")],
    'de': [("Welche Art von Schutz wird angewendet?", "Dem PDF wird ein Öffnungspasswort (Benutzerpasswort) mit AES-128-Verschlüsselung hinzugefügt. Das Dokument kann ohne dieses Passwort nicht geöffnet werden."), ("Kann ich Bearbeitungsbeschränkungen separat festlegen?", "Derzeit wendet FusionPDF ein vollständiges Öffnungspasswort an. Nur Bearbeitungsbeschränkungen ohne Öffnungspasswort sind nicht verfügbar.")],
    'pt': [("Que tipo de proteção é aplicada?", "Uma palavra-passe de abertura (user password) é adicionada ao PDF com encriptação AES-128. O documento não pode ser aberto sem esta palavra-passe."), ("Posso definir restrições de edição separadamente?", "Atualmente, o FusionPDF aplica uma palavra-passe de abertura completa. Restrições apenas de edição sem palavra-passe de abertura não estão disponíveis.")],
    'it': [("Che tipo di protezione viene applicata?", "Una password di apertura (user password) viene aggiunta al PDF con crittografia AES-128. Il documento non può essere aperto senza questa password."), ("Posso impostare restrizioni di modifica separatamente?", "Attualmente FusionPDF applica una password di apertura completa. Le restrizioni di sola modifica senza password di apertura non sono disponibili.")],
  },
  'flatten-forms': {
    'fr': [("Que fait l'aplatissement d'un formulaire ?", "L'aplatissement convertit les champs de formulaire interactifs (texte, cases à cocher, listes) en contenu fixe. Le PDF devient non-éditable."), ("Puis-je modifier le PDF après l'aplatissement ?", "Non — une fois aplati, le contenu des champs est intégré définitivement dans la page. C'est irréversible sans l'original.")],
    'en': [("What does flattening a form do?", "Flattening converts interactive form fields (text, checkboxes, dropdowns) into fixed content. The PDF becomes non-editable."), ("Can I still edit the PDF after flattening?", "No — once flattened, the field content is permanently embedded into the page. It is irreversible without the original.")],
    'es': [("¿Qué hace aplanar un formulario?", "Aplanar convierte los campos de formulario interactivos (texto, casillas, listas) en contenido fijo. El PDF se vuelve no editable."), ("¿Puedo editar el PDF después de aplanarlo?", "No — una vez aplanado, el contenido de los campos queda permanentemente integrado en la página. Es irreversible sin el original.")],
    'de': [("Was bewirkt das Reduzieren eines Formulars?", "Das Reduzieren konvertiert interaktive Formularfelder (Text, Kontrollkästchen, Dropdowns) in festen Inhalt. Das PDF wird nicht editierbar."), ("Kann ich das PDF nach dem Reduzieren noch bearbeiten?", "Nein — einmal reduziert, wird der Feldinhalt dauerhaft in die Seite eingebettet. Ohne das Original ist es unumkehrbar.")],
    'pt': [("O que faz o achatamento de um formulário?", "O achatamento converte campos de formulário interativos (texto, caixas de seleção, listas) em conteúdo fixo. O PDF torna-se não editável."), ("Posso editar o PDF depois de o achatar?", "Não — uma vez achatado, o conteúdo dos campos fica permanentemente incorporado na página. É irreversível sem o original.")],
    'it': [("Cosa fa l'appiattimento di un modulo?", "L'appiattimento converte i campi del modulo interattivi (testo, caselle di controllo, menu a discesa) in contenuto fisso. Il PDF diventa non modificabile."), ("Posso modificare il PDF dopo l'appiattimento?", "No — una volta appiattito, il contenuto dei campi è incorporato definitivamente nella pagina. È irreversibile senza l'originale.")],
  },
  'grayscale': {
    'fr': [("La conversion en niveaux de gris réduit-elle la taille du fichier ?", "Légèrement oui. La suppression des informations de couleur réduit généralement le fichier de 10 à 30%, selon le contenu."), ("La conversion est-elle réversible ?", "Non — une fois converti en niveaux de gris, les informations de couleur originales sont perdues. Conservez toujours une copie en couleur.")],
    'en': [("Does converting to grayscale reduce file size?", "Slightly, yes. Removing color information typically reduces the file by 10–30%, depending on the content."), ("Is the conversion reversible?", "No — once converted to grayscale, the original color information is lost. Always keep a colored copy.")],
    'es': [("¿Convertir a escala de grises reduce el tamaño del archivo?", "Ligeramente, sí. Eliminar la información de color generalmente reduce el archivo entre un 10-30%, dependiendo del contenido."), ("¿La conversión es reversible?", "No — una vez convertido a escala de grises, la información de color original se pierde. Guarda siempre una copia en color.")],
    'de': [("Reduziert die Umwandlung in Graustufen die Dateigröße?", "Leicht, ja. Das Entfernen von Farbinformationen reduziert die Datei in der Regel um 10–30%, abhängig vom Inhalt."), ("Ist die Umwandlung umkehrbar?", "Nein — einmal in Graustufen umgewandelt, gehen die ursprünglichen Farbinformationen verloren. Bewahren Sie immer eine farbige Kopie auf.")],
    'pt': [("A conversão para escala de cinzentos reduz o tamanho do ficheiro?", "Ligeiramente, sim. Remover as informações de cor geralmente reduz o ficheiro em 10-30%, dependendo do conteúdo."), ("A conversão é reversível?", "Não — uma vez convertido para escala de cinzentos, as informações de cor originais são perdidas. Guarde sempre uma cópia colorida.")],
    'it': [("La conversione in scala di grigi riduce le dimensioni del file?", "Leggermente, sì. La rimozione delle informazioni sul colore riduce generalmente il file del 10-30%, a seconda del contenuto."), ("La conversione è reversibile?", "No — una volta convertito in scala di grigi, le informazioni sul colore originali vengono perse. Conserva sempre una copia colorata.")],
  },
  'remove-metadata': {
    'fr': [("Quelles métadonnées sont supprimées ?", "L'auteur, le titre, le sujet, les mots-clés, le logiciel de création, la date de création et de modification, ainsi que d'autres champs XMP sont supprimés."), ("Pourquoi supprimer les métadonnées d'un PDF ?", "Pour protéger votre vie privée : les métadonnées peuvent révéler votre nom, votre organisation et l'historique de création du document.")],
    'en': [("What metadata is removed?", "Author, title, subject, keywords, creator software, creation and modification dates, and other XMP fields are removed."), ("Why remove metadata from a PDF?", "To protect your privacy: metadata can reveal your name, organization and the document creation history.")],
    'es': [("¿Qué metadatos se eliminan?", "Se eliminan el autor, el título, el asunto, las palabras clave, el software creador, las fechas de creación y modificación, y otros campos XMP."), ("¿Por qué eliminar metadatos de un PDF?", "Para proteger tu privacidad: los metadatos pueden revelar tu nombre, organización e historial de creación del documento.")],
    'de': [("Welche Metadaten werden entfernt?", "Autor, Titel, Betreff, Schlüsselwörter, Erstellungssoftware, Erstellungs- und Änderungsdaten sowie andere XMP-Felder werden entfernt."), ("Warum Metadaten aus einem PDF entfernen?", "Um Ihre Privatsphäre zu schützen: Metadaten können Ihren Namen, Ihre Organisation und die Dokumenterstellungsgeschichte preisgeben.")],
    'pt': [("Que metadados são removidos?", "Autor, título, assunto, palavras-chave, software criador, datas de criação e modificação, e outros campos XMP são removidos."), ("Por que remover metadados de um PDF?", "Para proteger a sua privacidade: os metadados podem revelar o seu nome, organização e o histórico de criação do documento.")],
    'it': [("Quali metadati vengono rimossi?", "Vengono rimossi autore, titolo, argomento, parole chiave, software di creazione, date di creazione e modifica e altri campi XMP."), ("Perché rimuovere i metadati da un PDF?", "Per proteggere la tua privacy: i metadati possono rivelare il tuo nome, la tua organizzazione e la cronologia di creazione del documento.")],
  },
  'header-footer': {
    'fr': [("Puis-je utiliser des variables dans les en-têtes et pieds de page ?", "Oui — vous pouvez insérer le numéro de page ({page}), le nombre total de pages ({total}) et la date ({date}) dynamiquement."), ("Puis-je mettre des en-têtes différents par page ?", "L'outil applique le même en-tête/pied de page à toutes les pages. Pour des en-têtes variables, combinez d'abord vos sections puis ajoutez les en-têtes.")],
    'en': [("Can I use variables in headers and footers?", "Yes — you can insert the page number ({page}), total pages ({total}) and date ({date}) dynamically."), ("Can I have different headers per page?", "The tool applies the same header/footer to all pages. For variable headers, split your document into sections first, add headers, then merge.")],
    'es': [("¿Puedo usar variables en los encabezados y pies de página?", "Sí — puedes insertar el número de página ({page}), el total de páginas ({total}) y la fecha ({date}) dinámicamente."), ("¿Puedo tener encabezados diferentes por página?", "La herramienta aplica el mismo encabezado/pie a todas las páginas. Para encabezados variables, divide tu documento primero, añade encabezados y luego fusiona.")],
    'de': [("Kann ich Variablen in Kopf- und Fußzeilen verwenden?", "Ja — Sie können die Seitennummer ({page}), Gesamtseiten ({total}) und Datum ({date}) dynamisch einfügen."), ("Kann ich pro Seite unterschiedliche Kopfzeilen haben?", "Das Tool wendet dieselbe Kopf-/Fußzeile auf alle Seiten an. Für variable Kopfzeilen teilen Sie das Dokument zuerst auf, fügen Kopfzeilen hinzu und führen es dann zusammen.")],
    'pt': [("Posso usar variáveis nos cabeçalhos e rodapés?", "Sim — pode inserir o número de página ({page}), o total de páginas ({total}) e a data ({date}) dinamicamente."), ("Posso ter cabeçalhos diferentes por página?", "A ferramenta aplica o mesmo cabeçalho/rodapé a todas as páginas. Para cabeçalhos variáveis, divida o documento primeiro, adicione cabeçalhos e depois funda-os.")],
    'it': [("Posso usare variabili nelle intestazioni e nei piè di pagina?", "Sì — puoi inserire il numero di pagina ({page}), il totale delle pagine ({total}) e la data ({date}) dinamicamente."), ("Posso avere intestazioni diverse per pagina?", "Lo strumento applica la stessa intestazione/piè di pagina a tutte le pagine. Per intestazioni variabili, dividi prima il documento, aggiungi le intestazioni e poi uniscile.")],
  },
  'crop': {
    'fr': [("Le recadrage supprime-t-il le contenu en dehors de la zone ?", "Non — en PDF, le recadrage masque le contenu mais ne le supprime pas. Le contenu peut être récupéré avec certains logiciels. Pour supprimer définitivement, utilisez l'outil Caviarder."), ("Puis-je recadrer toutes les pages à la même taille ?", "Oui — la zone de recadrage définie est appliquée à toutes les pages du document.")],
    'en': [("Does cropping delete content outside the crop area?", "No — in PDF, cropping hides content but does not delete it. Content may be recovered with some software. To permanently remove content, use the Redact tool."), ("Can I crop all pages to the same size?", "Yes — the defined crop area is applied to all pages of the document.")],
    'es': [("¿El recorte elimina el contenido fuera del área de recorte?", "No — en PDF, recortar oculta el contenido pero no lo elimina. El contenido puede recuperarse con cierto software. Para eliminar permanentemente, usa la herramienta Redactar."), ("¿Puedo recortar todas las páginas al mismo tamaño?", "Sí — el área de recorte definida se aplica a todas las páginas del documento.")],
    'de': [("Löscht das Zuschneiden Inhalte außerhalb des Beschnittbereichs?", "Nein — beim PDF versteckt das Zuschneiden Inhalte, löscht sie aber nicht. Inhalte können mit bestimmter Software wiederhergestellt werden. Zum dauerhaften Entfernen verwenden Sie das Schwärzen-Tool."), ("Kann ich alle Seiten auf dieselbe Größe zuschneiden?", "Ja — der definierte Beschnittbereich wird auf alle Seiten des Dokuments angewendet.")],
    'pt': [("O recorte elimina o conteúdo fora da área de recorte?", "Não — em PDF, o recorte oculta o conteúdo mas não o elimina. O conteúdo pode ser recuperado com certos softwares. Para remover permanentemente, use a ferramenta Redigir."), ("Posso recortar todas as páginas com o mesmo tamanho?", "Sim — a área de recorte definida é aplicada a todas as páginas do documento.")],
    'it': [("Il ritaglio elimina il contenuto fuori dall'area di ritaglio?", "No — in PDF, il ritaglio nasconde il contenuto ma non lo elimina. Il contenuto può essere recuperato con alcuni software. Per rimuoverlo definitivamente, usa lo strumento Redigi."), ("Posso ritagliare tutte le pagine alla stessa dimensione?", "Sì — l'area di ritaglio definita viene applicata a tutte le pagine del documento.")],
  },
  'crop-margins': {
    'fr': [("Que fait la suppression des marges ?", "L'outil détecte automatiquement les marges blanches et recadre chaque page pour ne garder que le contenu utile, réduisant ainsi le format visuel du document."), ("Le texte sera-t-il coupé en supprimant les marges ?", "Non — l'outil détecte les limites du contenu réel et ne coupe que les espaces blancs vides autour, sans toucher au texte ou aux images.")],
    'en': [("What does removing margins do?", "The tool automatically detects white margins and crops each page to keep only the useful content, reducing the visual size of the document."), ("Will text be cut off when removing margins?", "No — the tool detects real content boundaries and only removes empty white space, without touching text or images.")],
    'es': [("¿Qué hace eliminar los márgenes?", "La herramienta detecta automáticamente los márgenes blancos y recorta cada página para conservar solo el contenido útil, reduciendo el tamaño visual del documento."), ("¿Se cortará el texto al eliminar los márgenes?", "No — la herramienta detecta los límites del contenido real y solo elimina el espacio en blanco vacío, sin tocar el texto ni las imágenes.")],
    'de': [("Was bewirkt das Entfernen von Rändern?", "Das Tool erkennt automatisch weiße Ränder und schneidet jede Seite so zu, dass nur der nützliche Inhalt erhalten bleibt, was die visuelle Größe des Dokuments reduziert."), ("Wird Text beim Entfernen von Rändern abgeschnitten?", "Nein — das Tool erkennt echte Inhaltsgrenzen und entfernt nur leere weiße Bereiche, ohne Text oder Bilder zu berühren.")],
    'pt': [("O que faz a remoção de margens?", "A ferramenta deteta automaticamente as margens brancas e recorta cada página para manter apenas o conteúdo útil, reduzindo o tamanho visual do documento."), ("O texto será cortado ao remover as margens?", "Não — a ferramenta deteta os limites do conteúdo real e remove apenas os espaços brancos vazios, sem tocar no texto ou nas imagens.")],
    'it': [("Cosa fa la rimozione dei margini?", "Lo strumento rileva automaticamente i margini bianchi e ritaglia ogni pagina per mantenere solo il contenuto utile, riducendo le dimensioni visive del documento."), ("Il testo verrà tagliato rimuovendo i margini?", "No — lo strumento rileva i limiti del contenuto reale e rimuove solo gli spazi bianchi vuoti, senza toccare testo o immagini.")],
  },
  'delete-pages': {
    'fr': [("Puis-je supprimer plusieurs pages à la fois ?", "Oui — entrez les numéros de pages séparés par des virgules ou en plages (ex : 1, 3-5, 8) pour les supprimer toutes en une seule opération."), ("La suppression de pages est-elle irréversible ?", "Oui, le PDF téléchargé ne contient plus les pages supprimées. Votre fichier original sur votre appareil reste intact.")],
    'en': [("Can I delete multiple pages at once?", "Yes — enter page numbers separated by commas or as ranges (e.g. 1, 3-5, 8) to delete them all in one operation."), ("Is deleting pages irreversible?", "Yes, the downloaded PDF no longer contains the deleted pages. Your original file on your device remains intact.")],
    'es': [("¿Puedo eliminar varias páginas a la vez?", "Sí — introduce los números de página separados por comas o como rangos (p. ej. 1, 3-5, 8) para eliminarlos todos en una sola operación."), ("¿Eliminar páginas es irreversible?", "Sí, el PDF descargado ya no contiene las páginas eliminadas. Tu archivo original en tu dispositivo permanece intacto.")],
    'de': [("Kann ich mehrere Seiten auf einmal löschen?", "Ja — geben Sie Seitennummern durch Kommas getrennt oder als Bereiche ein (z. B. 1, 3-5, 8), um sie alle in einem Vorgang zu löschen."), ("Ist das Löschen von Seiten unumkehrbar?", "Ja, das heruntergeladene PDF enthält die gelöschten Seiten nicht mehr. Ihre Originaldatei auf Ihrem Gerät bleibt unverändert.")],
    'pt': [("Posso eliminar várias páginas de uma vez?", "Sim — insira números de página separados por vírgulas ou como intervalos (ex: 1, 3-5, 8) para os eliminar todos numa única operação."), ("A eliminação de páginas é irreversível?", "Sim, o PDF transferido já não contém as páginas eliminadas. O ficheiro original no seu dispositivo permanece intacto.")],
    'it': [("Posso eliminare più pagine contemporaneamente?", "Sì — inserisci i numeri di pagina separati da virgole o come intervalli (es. 1, 3-5, 8) per eliminarli tutti in un'unica operazione."), ("L'eliminazione delle pagine è irreversibile?", "Sì, il PDF scaricato non contiene più le pagine eliminate. Il file originale sul tuo dispositivo rimane intatto.")],
  },
  'duplicate-pages': {
    'fr': [("Puis-je dupliquer une page plusieurs fois ?", "Oui — spécifiez combien de copies vous souhaitez pour chaque page sélectionnée."), ("Pourquoi aurais-je besoin de dupliquer des pages ?", "Utile pour créer des modèles, des formulaires à répétition, ou ajouter des pages de séparation identiques dans un document.")],
    'en': [("Can I duplicate a page multiple times?", "Yes — specify how many copies you want for each selected page."), ("Why would I need to duplicate pages?", "Useful for creating templates, repetitive forms, or adding identical separator pages throughout a document.")],
    'es': [("¿Puedo duplicar una página varias veces?", "Sí — especifica cuántas copias deseas para cada página seleccionada."), ("¿Por qué necesitaría duplicar páginas?", "Útil para crear plantillas, formularios repetitivos o añadir páginas separadoras idénticas en un documento.")],
    'de': [("Kann ich eine Seite mehrmals duplizieren?", "Ja — geben Sie an, wie viele Kopien Sie für jede ausgewählte Seite möchten."), ("Warum würde ich Seiten duplizieren müssen?", "Nützlich zum Erstellen von Vorlagen, sich wiederholenden Formularen oder zum Hinzufügen identischer Trennseiten in einem Dokument.")],
    'pt': [("Posso duplicar uma página várias vezes?", "Sim — especifique quantas cópias pretende para cada página selecionada."), ("Para que precisaria de duplicar páginas?", "Útil para criar modelos, formulários repetitivos ou adicionar páginas separadoras idênticas num documento.")],
    'it': [("Posso duplicare una pagina più volte?", "Sì — specifica quante copie vuoi per ogni pagina selezionata."), ("Perché avrei bisogno di duplicare le pagine?", "Utile per creare modelli, moduli ripetitivi o aggiungere pagine separatrici identiche in un documento.")],
  },
  'extract-text': {
    'fr': [("Dans quel format le texte est-il extrait ?", "Le texte est extrait en plain text (.txt), préservant l'ordre de lecture des blocs de contenu."), ("L'extraction fonctionne-t-elle sur les PDF scannés ?", "Non — les PDF scannés contiennent des images, pas du texte. Utilisez d'abord l'outil OCR pour reconnaître le texte, puis extrayez-le.")],
    'en': [("What format is the extracted text in?", "Text is extracted as plain text (.txt), preserving the reading order of content blocks."), ("Does text extraction work on scanned PDFs?", "No — scanned PDFs contain images, not text. Use the OCR tool first to recognize the text, then extract it.")],
    'es': [("¿En qué formato se extrae el texto?", "El texto se extrae como texto plano (.txt), preservando el orden de lectura de los bloques de contenido."), ("¿Funciona la extracción de texto en PDFs escaneados?", "No — los PDFs escaneados contienen imágenes, no texto. Usa primero la herramienta OCR para reconocer el texto y luego extráelo.")],
    'de': [("In welchem Format wird der Text extrahiert?", "Text wird als Klartext (.txt) extrahiert, wobei die Lesereihenfolge der Inhaltsblöcke beibehalten wird."), ("Funktioniert die Textextraktion bei gescannten PDFs?", "Nein — gescannte PDFs enthalten Bilder, keinen Text. Verwenden Sie zuerst das OCR-Tool, um den Text zu erkennen, und extrahieren Sie ihn dann.")],
    'pt': [("Em que formato é extraído o texto?", "O texto é extraído como texto simples (.txt), preservando a ordem de leitura dos blocos de conteúdo."), ("A extração de texto funciona em PDFs digitalizados?", "Não — os PDFs digitalizados contêm imagens, não texto. Use primeiro a ferramenta OCR para reconhecer o texto e depois extraia-o.")],
    'it': [("In quale formato viene estratto il testo?", "Il testo viene estratto come testo normale (.txt), preservando l'ordine di lettura dei blocchi di contenuto."), ("L'estrazione del testo funziona sui PDF scansionati?", "No — i PDF scansionati contengono immagini, non testo. Usa prima lo strumento OCR per riconoscere il testo e poi estrailo.")],
  },
  'interleave': {
    'fr': [("À quoi sert l'interfoliation de PDF ?", "Elle est utile pour combiner le recto et le verso d'un document scanné en deux passes : un PDF de pages impaires, un de pages paires, réassemblés en ordre correct."), ("Les deux PDF doivent-ils avoir le même nombre de pages ?", "Non — si les PDF ont des nombres de pages différents, les pages du plus court sont insérées en premier, puis les pages restantes du plus long sont ajoutées à la fin.")],
    'en': [("What is interleaving PDFs used for?", "It is useful for combining the front and back sides of a double-sided document scanned in two passes: one PDF of odd pages, one of even pages, reassembled in correct order."), ("Do the two PDFs need the same number of pages?", "No — if the PDFs have different page counts, the shorter one's pages are interleaved first, then the remaining pages of the longer one are appended.")],
    'es': [("¿Para qué sirve la interfolación de PDFs?", "Es útil para combinar el anverso y el reverso de un documento de doble cara escaneado en dos pasadas: un PDF de páginas impares, uno de páginas pares, reensamblados en el orden correcto."), ("¿Los dos PDFs necesitan el mismo número de páginas?", "No — si los PDFs tienen diferente número de páginas, las del más corto se intercalan primero, luego se añaden las páginas restantes del más largo.")],
    'de': [("Wofür wird das Verschachteln von PDFs verwendet?", "Es ist nützlich zum Kombinieren von Vorder- und Rückseiten eines doppelseitig gescannten Dokuments: ein PDF mit ungeraden Seiten, eines mit geraden, in der richtigen Reihenfolge zusammengesetzt."), ("Müssen die beiden PDFs die gleiche Seitenanzahl haben?", "Nein — wenn die PDFs unterschiedliche Seitenzahlen haben, werden die Seiten des kürzeren zuerst verschachtelt, dann werden die restlichen Seiten des längeren angehängt.")],
    'pt': [("Para que serve a interfolação de PDFs?", "É útil para combinar o frente e o verso de um documento de dois lados digitalizado em duas passagens: um PDF de páginas ímpares, um de páginas pares, remontados na ordem correta."), ("Os dois PDFs precisam de ter o mesmo número de páginas?", "Não — se os PDFs tiverem números de páginas diferentes, as do mais curto são interfoladas primeiro, depois as páginas restantes do mais longo são adicionadas.")],
    'it': [("A cosa serve l'interfolazione di PDF?", "È utile per combinare le pagine fronte e retro di un documento scansionato in due passate: un PDF di pagine dispari, uno di pagine pari, rimontati nell'ordine corretto."), ("I due PDF devono avere lo stesso numero di pagine?", "No — se i PDF hanno numeri di pagine diversi, le pagine del più corto vengono prima interfolate, poi le pagine rimanenti del più lungo vengono aggiunte in fondo.")],
  },
  'booklet': {
    'fr': [("Qu'est-ce qu'un PDF livret ?", "Un PDF livret réorganise les pages pour que, une fois imprimées en recto-verso et pliées en deux, elles forment un livret dont les pages sont dans le bon ordre."), ("Comment imprimer un PDF livret ?", "Imprimez en recto-verso avec l'option 'reliure sur le bord court'. Pliez les feuilles en deux et agrafez au centre.")],
    'en': [("What is a booklet PDF?", "A booklet PDF reorders pages so that, when printed double-sided and folded in half, they form a booklet with pages in the correct order."), ("How do I print a booklet PDF?", "Print double-sided with the 'short-edge binding' option. Fold the sheets in half and staple in the center.")],
    'es': [("¿Qué es un PDF de folleto?", "Un PDF de folleto reordena las páginas para que, al imprimirse a doble cara y doblarse por la mitad, formen un folleto con las páginas en el orden correcto."), ("¿Cómo imprimo un PDF de folleto?", "Imprime a doble cara con la opción 'encuadernación en borde corto'. Dobla las hojas por la mitad y grapa en el centro.")],
    'de': [("Was ist ein Broschüren-PDF?", "Ein Broschüren-PDF ordnet Seiten so um, dass sie beim doppelseitigen Drucken und Falten in der Mitte ein Heft mit Seiten in der richtigen Reihenfolge bilden."), ("Wie drucke ich ein Broschüren-PDF?", "Drucken Sie doppelseitig mit der Option 'Bindung an der kurzen Seite'. Falten Sie die Blätter in der Mitte und heften Sie sie in der Mitte.")],
    'pt': [("O que é um PDF de desdobrável?", "Um PDF de desdobrável reorganiza as páginas para que, ao imprimir frente-e-verso e dobrar ao meio, formem um desdobrável com as páginas na ordem correta."), ("Como imprimo um PDF de desdobrável?", "Imprima frente-e-verso com a opção 'encadernação no canto curto'. Dobre as folhas ao meio e agrafar no centro.")],
    'it': [("Cos'è un PDF libretto?", "Un PDF libretto riordina le pagine in modo che, quando stampate fronte-retro e piegate a metà, formino un libretto con le pagine nell'ordine corretto."), ("Come stampo un PDF libretto?", "Stampa fronte-retro con l'opzione 'rilegatura sul lato corto'. Piega i fogli a metà e pinzali al centro.")],
  },
  'n-up': {
    'fr': [("Qu'est-ce que la mise en page N-up ?", "Le N-up permet d'imprimer plusieurs pages d'un PDF sur une seule feuille : 2-up (2 pages par feuille) ou 4-up (4 pages par feuille). Utile pour économiser du papier."), ("Quelles dispositions sont disponibles ?", "FusionPDF propose la disposition 2-up (2 pages côte à côte) et 4-up (2×2 pages sur une feuille).")],
    'en': [("What does N-up layout mean?", "N-up allows you to print multiple PDF pages on a single sheet: 2-up (2 pages per sheet) or 4-up (4 pages per sheet). Useful to save paper."), ("Which layouts are available?", "FusionPDF offers 2-up layout (2 pages side by side) and 4-up layout (2×2 pages on one sheet).")],
    'es': [("¿Qué significa la disposición N-up?", "N-up permite imprimir varias páginas de un PDF en una sola hoja: 2-up (2 páginas por hoja) o 4-up (4 páginas por hoja). Útil para ahorrar papel."), ("¿Qué disposiciones están disponibles?", "FusionPDF ofrece la disposición 2-up (2 páginas lado a lado) y 4-up (2×2 páginas en una hoja).")],
    'de': [("Was bedeutet N-up-Layout?", "N-up ermöglicht es, mehrere PDF-Seiten auf einem Blatt zu drucken: 2-up (2 Seiten pro Blatt) oder 4-up (4 Seiten pro Blatt). Nützlich zum Papier sparen."), ("Welche Layouts sind verfügbar?", "FusionPDF bietet das 2-up-Layout (2 Seiten nebeneinander) und das 4-up-Layout (2×2 Seiten auf einem Blatt).")],
    'pt': [("O que significa disposição N-up?", "N-up permite imprimir várias páginas de um PDF numa única folha: 2-up (2 páginas por folha) ou 4-up (4 páginas por folha). Útil para poupar papel."), ("Que disposições estão disponíveis?", "O FusionPDF oferece a disposição 2-up (2 páginas lado a lado) e 4-up (2×2 páginas numa folha).")],
    'it': [("Cosa significa layout N-up?", "N-up consente di stampare più pagine PDF su un singolo foglio: 2-up (2 pagine per foglio) o 4-up (4 pagine per foglio). Utile per risparmiare carta."), ("Quali layout sono disponibili?", "FusionPDF offre il layout 2-up (2 pagine affiancate) e il layout 4-up (2×2 pagine su un foglio).")],
  },
  'insert-blank': {
    'fr': [("Puis-je insérer plusieurs pages vierges à la fois ?", "Oui — spécifiez le nombre de pages vierges à insérer et la position (avant ou après une page donnée)."), ("Quelle est la taille des pages vierges insérées ?", "Les pages vierges insérées adoptent la même taille que la page adjacente dans le document, assurant une cohérence visuelle.")],
    'en': [("Can I insert multiple blank pages at once?", "Yes — specify how many blank pages to insert and the position (before or after a given page)."), ("What size are the inserted blank pages?", "Inserted blank pages adopt the same size as the adjacent page in the document, ensuring visual consistency.")],
    'es': [("¿Puedo insertar varias páginas en blanco a la vez?", "Sí — especifica cuántas páginas en blanco insertar y la posición (antes o después de una página determinada)."), ("¿Qué tamaño tienen las páginas en blanco insertadas?", "Las páginas en blanco insertadas adoptan el mismo tamaño que la página adyacente en el documento, asegurando coherencia visual.")],
    'de': [("Kann ich mehrere Leerseiten auf einmal einfügen?", "Ja — geben Sie an, wie viele Leerseiten eingefügt werden sollen und die Position (vor oder nach einer bestimmten Seite)."), ("Welche Größe haben die eingefügten Leerseiten?", "Eingefügte Leerseiten übernehmen die Größe der angrenzenden Seite im Dokument, um visuelle Konsistenz zu gewährleisten.")],
    'pt': [("Posso inserir várias páginas em branco de uma vez?", "Sim — especifique quantas páginas em branco inserir e a posição (antes ou depois de uma determinada página)."), ("Qual é o tamanho das páginas em branco inseridas?", "As páginas em branco inseridas adotam o mesmo tamanho que a página adjacente no documento, garantindo consistência visual.")],
    'it': [("Posso inserire più pagine vuote contemporaneamente?", "Sì — specifica quante pagine vuote inserire e la posizione (prima o dopo una determinata pagina)."), ("Che dimensione hanno le pagine vuote inserite?", "Le pagine vuote inserite adottano le stesse dimensioni della pagina adiacente nel documento, garantendo coerenza visiva.")],
  },
  'html-to-pdf': {
    'fr': [("Quelles fonctionnalités HTML/CSS sont supportées ?", "FusionPDF convertit le HTML collé directement. Les styles CSS inline et les balises standard sont supportés. Les ressources externes (images distantes, polices web) peuvent ne pas se charger."), ("Puis-je convertir une URL de page web en PDF ?", "Non — l'outil convertit le code HTML que vous collez directement, pas une URL. Copiez le code source de la page pour l'utiliser.")],
    'en': [("What HTML/CSS features are supported?", "FusionPDF converts HTML pasted directly. Inline CSS styles and standard tags are supported. External resources (remote images, web fonts) may not load."), ("Can I convert a web page URL to PDF?", "No — the tool converts the HTML code you paste directly, not a URL. Copy the page source code to use it.")],
    'es': [("¿Qué características HTML/CSS son compatibles?", "FusionPDF convierte el HTML pegado directamente. Los estilos CSS en línea y las etiquetas estándar son compatibles. Los recursos externos (imágenes remotas, fuentes web) pueden no cargarse."), ("¿Puedo convertir una URL de página web a PDF?", "No — la herramienta convierte el código HTML que pegas directamente, no una URL. Copia el código fuente de la página para usarlo.")],
    'de': [("Welche HTML/CSS-Funktionen werden unterstützt?", "FusionPDF konvertiert direkt eingefügtes HTML. Inline-CSS-Stile und Standard-Tags werden unterstützt. Externe Ressourcen (Remote-Bilder, Web-Schriften) werden möglicherweise nicht geladen."), ("Kann ich eine Webseiten-URL in PDF konvertieren?", "Nein — das Tool konvertiert den HTML-Code, den Sie direkt einfügen, keine URL. Kopieren Sie den Quellcode der Seite, um ihn zu verwenden.")],
    'pt': [("Que funcionalidades HTML/CSS são suportadas?", "O FusionPDF converte HTML colado diretamente. Estilos CSS inline e tags padrão são suportados. Recursos externos (imagens remotas, fontes web) podem não carregar."), ("Posso converter uma URL de página web para PDF?", "Não — a ferramenta converte o código HTML que cola diretamente, não uma URL. Copie o código-fonte da página para utilizá-lo.")],
    'it': [("Quali funzionalità HTML/CSS sono supportate?", "FusionPDF converte l'HTML incollato direttamente. Gli stili CSS inline e i tag standard sono supportati. Le risorse esterne (immagini remote, font web) potrebbero non caricarsi."), ("Posso convertire un URL di pagina web in PDF?", "No — lo strumento converte il codice HTML che incolli direttamente, non un URL. Copia il sorgente della pagina per utilizzarlo.")],
  },
  'scan-to-pdf': {
    'fr': [("Quels types de fichiers puis-je convertir en PDF ?", "Vous pouvez importer des images JPG, PNG et WEBP depuis votre appareil photo ou scanner pour les combiner en un seul PDF."), ("Puis-je combiner plusieurs scans en un seul PDF ?", "Oui — ajoutez plusieurs images à la fois et réorganisez-les par glisser-déposer avant de générer le PDF final.")],
    'en': [("Which file types can I scan to PDF?", "You can import JPG, PNG and WEBP images from your camera or scanner to combine them into a single PDF."), ("Can I combine multiple scans into one PDF?", "Yes — add multiple images at once and rearrange them by drag-and-drop before generating the final PDF.")],
    'es': [("¿Qué tipos de archivos puedo escanear a PDF?", "Puedes importar imágenes JPG, PNG y WEBP desde tu cámara o escáner para combinarlas en un solo PDF."), ("¿Puedo combinar varios escaneos en un PDF?", "Sí — añade varias imágenes a la vez y reorganízalas arrastrando antes de generar el PDF final.")],
    'de': [("Welche Dateitypen kann ich zu PDF scannen?", "Sie können JPG-, PNG- und WEBP-Bilder von Ihrer Kamera oder Ihrem Scanner importieren, um sie in einem einzigen PDF zu kombinieren."), ("Kann ich mehrere Scans in einem PDF zusammenführen?", "Ja — fügen Sie mehrere Bilder auf einmal hinzu und ordnen Sie sie per Drag-and-Drop neu an, bevor Sie das endgültige PDF erstellen.")],
    'pt': [("Que tipos de ficheiros posso digitalizar para PDF?", "Pode importar imagens JPG, PNG e WEBP da sua câmara ou scanner para as combinar num único PDF."), ("Posso combinar várias digitalizações num único PDF?", "Sim — adicione várias imagens de uma vez e reorganize-as por arrastar antes de gerar o PDF final.")],
    'it': [("Quali tipi di file posso scansionare in PDF?", "Puoi importare immagini JPG, PNG e WEBP dalla tua fotocamera o scanner per combinarle in un unico PDF."), ("Posso combinare più scansioni in un unico PDF?", "Sì — aggiungi più immagini contemporaneamente e riorganizzale tramite trascinamento prima di generare il PDF finale.")],
  },
  'resize': {
    'fr': [("Quels formats de page sont disponibles ?", "A4, A3, Letter, Legal et d'autres formats standard sont disponibles. Vous pouvez aussi définir des dimensions personnalisées en millimètres."), ("Le redimensionnement affectera-t-il le contenu du PDF ?", "Le contenu est mis à l'échelle pour s'adapter au nouveau format. Pour éviter tout étirement, choisissez un format avec le même ratio que l'original.")],
    'en': [("Which page sizes are available?", "A4, A3, Letter, Legal and other standard sizes are available. You can also set custom dimensions in millimeters."), ("Will resizing affect the PDF content?", "Content is scaled to fit the new size. To avoid distortion, choose a size with the same aspect ratio as the original.")],
    'es': [("¿Qué tamaños de página están disponibles?", "Están disponibles A4, A3, Carta, Legal y otros tamaños estándar. También puedes establecer dimensiones personalizadas en milímetros."), ("¿El cambio de tamaño afectará al contenido del PDF?", "El contenido se escala para adaptarse al nuevo tamaño. Para evitar distorsiones, elige un tamaño con la misma relación de aspecto que el original.")],
    'de': [("Welche Seitengrößen sind verfügbar?", "A4, A3, Letter, Legal und andere Standardgrößen sind verfügbar. Sie können auch benutzerdefinierte Abmessungen in Millimetern festlegen."), ("Beeinflusst die Größenänderung den PDF-Inhalt?", "Inhalte werden skaliert, um in die neue Größe zu passen. Um Verzerrungen zu vermeiden, wählen Sie eine Größe mit demselben Seitenverhältnis wie das Original.")],
    'pt': [("Que tamanhos de página estão disponíveis?", "A4, A3, Carta, Legal e outros tamanhos padrão estão disponíveis. Também pode definir dimensões personalizadas em milímetros."), ("O redimensionamento afetará o conteúdo do PDF?", "O conteúdo é dimensionado para caber no novo tamanho. Para evitar distorções, escolha um tamanho com a mesma proporção do original.")],
    'it': [("Quali dimensioni di pagina sono disponibili?", "Sono disponibili A4, A3, Letter, Legal e altri formati standard. Puoi anche impostare dimensioni personalizzate in millimetri."), ("Il ridimensionamento influirà sul contenuto del PDF?", "Il contenuto viene ridimensionato per adattarsi al nuovo formato. Per evitare distorsioni, scegli un formato con lo stesso rapporto d'aspetto dell'originale.")],
  },
  'reverse': {
    'fr': [("Que signifie inverser les pages d'un PDF ?", "Inverser place les pages dans l'ordre inverse : la dernière page devient la première, et ainsi de suite. Utile pour corriger un scan en sens inverse."), ("L'inversion affecte-t-elle le contenu des pages individuelles ?", "Non — seul l'ordre des pages change. Le contenu de chaque page reste identique, non retourné.")],
    'en': [("What does reversing pages mean?", "Reversing puts pages in reverse order: the last page becomes the first, and so on. Useful to fix a document scanned in reverse."), ("Does reversing affect the content of individual pages?", "No — only the page order changes. The content of each page remains identical, not flipped.")],
    'es': [("¿Qué significa invertir páginas?", "Invertir coloca las páginas en orden inverso: la última página se convierte en la primera, y así sucesivamente. Útil para corregir un documento escaneado al revés."), ("¿Invertir afecta al contenido de las páginas individuales?", "No — solo cambia el orden de las páginas. El contenido de cada página permanece idéntico, no volteado.")],
    'de': [("Was bedeutet Seiten umkehren?", "Umkehren stellt Seiten in umgekehrter Reihenfolge dar: die letzte Seite wird zur ersten usw. Nützlich, um ein umgekehrt gescanntes Dokument zu korrigieren."), ("Beeinflusst das Umkehren den Inhalt einzelner Seiten?", "Nein — nur die Seitenreihenfolge ändert sich. Der Inhalt jeder Seite bleibt identisch, wird nicht gespiegelt.")],
    'pt': [("O que significa inverter as páginas?", "Inverter coloca as páginas em ordem inversa: a última página torna-se a primeira, e assim por diante. Útil para corrigir um documento digitalizado ao contrário."), ("A inversão afeta o conteúdo das páginas individuais?", "Não — apenas a ordem das páginas muda. O conteúdo de cada página permanece idêntico, não invertido.")],
    'it': [("Cosa significa invertire le pagine?", "Invertire mette le pagine in ordine inverso: l'ultima pagina diventa la prima, e così via. Utile per correggere un documento scansionato al contrario."), ("L'inversione influisce sul contenuto delle singole pagine?", "No — cambia solo l'ordine delle pagine. Il contenuto di ogni pagina rimane identico, non capovolto.")],
  },
  'repair': {
    'fr': [("Quels types de corruption peuvent être réparés ?", "FusionPDF peut réparer les PDF avec des structures xref corrompues, des en-têtes invalides ou des objets manquants. Les PDF gravement endommagés peuvent ne pas être récupérables."), ("Que faire si mon PDF ne peut pas être réparé ?", "Si la réparation échoue, essayez d'ouvrir le PDF dans Adobe Acrobat Reader ou Google Chrome et de le réimprimer en PDF depuis là.")],
    'en': [("What types of PDF corruption can be repaired?", "FusionPDF can repair PDFs with corrupted xref structures, invalid headers or missing objects. Severely damaged PDFs may not be recoverable."), ("What if my PDF cannot be repaired?", "If repair fails, try opening the PDF in Adobe Acrobat Reader or Google Chrome and re-printing it to PDF from there.")],
    'es': [("¿Qué tipos de corrupción de PDF se pueden reparar?", "FusionPDF puede reparar PDFs con estructuras xref corruptas, encabezados inválidos u objetos faltantes. Los PDFs gravemente dañados pueden no ser recuperables."), ("¿Qué pasa si mi PDF no puede ser reparado?", "Si la reparación falla, intenta abrir el PDF en Adobe Acrobat Reader o Google Chrome y volver a imprimirlo como PDF desde allí.")],
    'de': [("Welche Arten von PDF-Beschädigungen können repariert werden?", "FusionPDF kann PDFs mit beschädigten xref-Strukturen, ungültigen Headern oder fehlenden Objekten reparieren. Schwer beschädigte PDFs sind möglicherweise nicht wiederherstellbar."), ("Was tun, wenn mein PDF nicht repariert werden kann?", "Wenn die Reparatur fehlschlägt, versuchen Sie, das PDF in Adobe Acrobat Reader oder Google Chrome zu öffnen und es von dort als PDF zu drucken.")],
    'pt': [("Que tipos de corrupção de PDF podem ser reparados?", "O FusionPDF pode reparar PDFs com estruturas xref corrompidas, cabeçalhos inválidos ou objetos em falta. PDFs gravemente danificados podem não ser recuperáveis."), ("E se o meu PDF não puder ser reparado?", "Se a reparação falhar, tente abrir o PDF no Adobe Acrobat Reader ou Google Chrome e reimprimi-lo como PDF a partir daí.")],
    'it': [("Quali tipi di corruzione PDF possono essere riparati?", "FusionPDF può riparare PDF con strutture xref danneggiate, intestazioni non valide o oggetti mancanti. I PDF gravemente danneggiati potrebbero non essere recuperabili."), ("Cosa fare se il mio PDF non può essere riparato?", "Se la riparazione fallisce, prova ad aprire il PDF in Adobe Acrobat Reader o Google Chrome e ristamparlo come PDF da lì.")],
  },
  'pdfa': {
    'fr': [("Qu'est-ce que le format PDF/A ?", "PDF/A est une norme ISO pour l'archivage à long terme. Il garantit que le document pourra être affiché fidèlement dans le futur, sans dépendre de ressources externes."), ("Pourquoi convertir en PDF/A ?", "Pour la conservation légale ou administrative, pour l'archivage à long terme, ou lorsque des réglementations exigent ce format (ex : dossiers médicaux, juridiques).")],
    'en': [("What is PDF/A format?", "PDF/A is an ISO standard for long-term archiving. It ensures the document can be displayed faithfully in the future without depending on external resources."), ("Why convert to PDF/A?", "For legal or administrative preservation, long-term archiving, or when regulations require this format (e.g. medical or legal records).")],
    'es': [("¿Qué es el formato PDF/A?", "PDF/A es un estándar ISO para el archivado a largo plazo. Garantiza que el documento pueda mostrarse fielmente en el futuro sin depender de recursos externos."), ("¿Por qué convertir a PDF/A?", "Para la conservación legal o administrativa, el archivado a largo plazo, o cuando las regulaciones requieren este formato (p. ej. registros médicos o legales).")],
    'de': [("Was ist das PDF/A-Format?", "PDF/A ist ein ISO-Standard für die Langzeitarchivierung. Es stellt sicher, dass das Dokument in Zukunft ohne externe Ressourcen originalgetreu angezeigt werden kann."), ("Warum in PDF/A konvertieren?", "Für rechtliche oder administrative Aufbewahrung, Langzeitarchivierung oder wenn Vorschriften dieses Format erfordern (z. B. medizinische oder Rechtsdokumente).")],
    'pt': [("O que é o formato PDF/A?", "PDF/A é uma norma ISO para arquivamento a longo prazo. Garante que o documento possa ser exibido fielmente no futuro sem depender de recursos externos."), ("Por que converter para PDF/A?", "Para preservação legal ou administrativa, arquivamento a longo prazo, ou quando regulamentos exigem este formato (ex: registros médicos ou legais).")],
    'it': [("Cos'è il formato PDF/A?", "PDF/A è uno standard ISO per l'archiviazione a lungo termine. Garantisce che il documento possa essere visualizzato fedelmente in futuro senza dipendere da risorse esterne."), ("Perché convertire in PDF/A?", "Per la conservazione legale o amministrativa, l'archiviazione a lungo termine, o quando le normative richiedono questo formato (es. documenti medici o legali).")],
  },
  'redact': {
    'fr': [("La rédaction est-elle permanente ?", "Oui — FusionPDF supprime définitivement le contenu sous les zones caviarées. Le texte original ne peut pas être récupéré dans le PDF téléchargé."), ("Puis-je caviarder plusieurs zones à la fois ?", "Oui — dessinez autant de rectangles de rédaction que nécessaire sur les pages avant d'appliquer la rédaction.")],
    'en': [("Is redaction permanent?", "Yes — FusionPDF permanently removes content under redacted areas. The original text cannot be recovered from the downloaded PDF."), ("Can I redact multiple areas at once?", "Yes — draw as many redaction rectangles as needed on the pages before applying the redaction.")],
    'es': [("¿La redacción es permanente?", "Sí — FusionPDF elimina permanentemente el contenido bajo las áreas redactadas. El texto original no puede recuperarse del PDF descargado."), ("¿Puedo redactar varias áreas a la vez?", "Sí — dibuja tantos rectángulos de redacción como necesites en las páginas antes de aplicar la redacción.")],
    'de': [("Ist die Schwärzung dauerhaft?", "Ja — FusionPDF entfernt den Inhalt unter den geschwärzten Bereichen dauerhaft. Der Originaltext kann aus dem heruntergeladenen PDF nicht wiederhergestellt werden."), ("Kann ich mehrere Bereiche auf einmal schwärzen?", "Ja — zeichnen Sie so viele Schwärzungsrechtecke wie nötig auf den Seiten, bevor Sie die Schwärzung anwenden.")],
    'pt': [("A redação é permanente?", "Sim — o FusionPDF remove permanentemente o conteúdo sob as áreas redigidas. O texto original não pode ser recuperado do PDF transferido."), ("Posso redigir várias áreas ao mesmo tempo?", "Sim — desenhe tantos retângulos de redação quantos necessitar nas páginas antes de aplicar a redação.")],
    'it': [("La redazione è permanente?", "Sì — FusionPDF rimuove definitivamente il contenuto sotto le aree redatte. Il testo originale non può essere recuperato dal PDF scaricato."), ("Posso redigere più aree contemporaneamente?", "Sì — disegna quanti rettangoli di redazione necessari sulle pagine prima di applicare la redazione.")],
  },
  'remove-annotations': {
    'fr': [("Quels types d'annotations sont supprimés ?", "Commentaires, surlignages, notes collantes, tampons, liens et dessins sont tous supprimés. Le contenu original de la page reste intact."), ("Puis-je supprimer uniquement certains types d'annotations ?", "L'outil supprime toutes les annotations en une seule opération. Pour une suppression sélective, utilisez un logiciel PDF dédié comme Adobe Acrobat.")],
    'en': [("What types of annotations are removed?", "Comments, highlights, sticky notes, stamps, links and drawings are all removed. The original page content remains intact."), ("Can I remove only specific types of annotations?", "The tool removes all annotations in one operation. For selective removal, use dedicated PDF software such as Adobe Acrobat.")],
    'es': [("¿Qué tipos de anotaciones se eliminan?", "Se eliminan comentarios, resaltados, notas adhesivas, sellos, enlaces y dibujos. El contenido original de la página permanece intacto."), ("¿Puedo eliminar solo ciertos tipos de anotaciones?", "La herramienta elimina todas las anotaciones en una sola operación. Para la eliminación selectiva, usa software PDF dedicado como Adobe Acrobat.")],
    'de': [("Welche Arten von Anmerkungen werden entfernt?", "Kommentare, Hervorhebungen, Haftnotizen, Stempel, Links und Zeichnungen werden alle entfernt. Der ursprüngliche Seiteninhalt bleibt intakt."), ("Kann ich nur bestimmte Arten von Anmerkungen entfernen?", "Das Tool entfernt alle Anmerkungen in einem Vorgang. Für selektives Entfernen verwenden Sie dedizierte PDF-Software wie Adobe Acrobat.")],
    'pt': [("Que tipos de anotações são removidas?", "Comentários, destaques, notas adesivas, carimbos, links e desenhos são todos removidos. O conteúdo original da página permanece intacto."), ("Posso remover apenas certos tipos de anotações?", "A ferramenta remove todas as anotações numa única operação. Para remoção seletiva, use software PDF dedicado como o Adobe Acrobat.")],
    'it': [("Quali tipi di annotazioni vengono rimossi?", "Commenti, evidenziazioni, note adesive, timbri, link e disegni vengono tutti rimossi. Il contenuto originale della pagina rimane intatto."), ("Posso rimuovere solo certi tipi di annotazioni?", "Lo strumento rimuove tutte le annotazioni in un'unica operazione. Per la rimozione selettiva, usa software PDF dedicato come Adobe Acrobat.")],
  },
  'sign': {
    'fr': [("Quel type de signature est ajouté ?", "FusionPDF ajoute une signature visuelle (image ou dessin) intégrée dans la page PDF. Ce n'est pas une signature électronique certifiée au sens légal."), ("La signature est-elle juridiquement contraignante ?", "Une signature visuelle n'a pas la même valeur qu'une signature électronique qualifiée. Pour des documents légaux importants, utilisez un service de signature certifiée.")],
    'en': [("What type of signature is added?", "FusionPDF adds a visual signature (image or drawing) embedded in the PDF page. This is not a legally certified electronic signature."), ("Is the signature legally binding?", "A visual signature does not carry the same weight as a qualified electronic signature. For important legal documents, use a certified signing service.")],
    'es': [("¿Qué tipo de firma se añade?", "FusionPDF añade una firma visual (imagen o dibujo) incrustada en la página PDF. No es una firma electrónica certificada legalmente."), ("¿Es la firma legalmente vinculante?", "Una firma visual no tiene el mismo valor que una firma electrónica cualificada. Para documentos legales importantes, usa un servicio de firma certificada.")],
    'de': [("Welche Art von Unterschrift wird hinzugefügt?", "FusionPDF fügt eine visuelle Unterschrift (Bild oder Zeichnung) hinzu, die in die PDF-Seite eingebettet ist. Dies ist keine rechtlich zertifizierte elektronische Unterschrift."), ("Ist die Unterschrift rechtlich bindend?", "Eine visuelle Unterschrift hat nicht denselben Stellenwert wie eine qualifizierte elektronische Unterschrift. Für wichtige Rechtsdokumente verwenden Sie einen zertifizierten Signierdienst.")],
    'pt': [("Que tipo de assinatura é adicionada?", "O FusionPDF adiciona uma assinatura visual (imagem ou desenho) incorporada na página PDF. Não é uma assinatura eletrónica certificada legalmente."), ("A assinatura tem validade legal?", "Uma assinatura visual não tem o mesmo valor que uma assinatura eletrónica qualificada. Para documentos legais importantes, use um serviço de assinatura certificada.")],
    'it': [("Che tipo di firma viene aggiunta?", "FusionPDF aggiunge una firma visiva (immagine o disegno) incorporata nella pagina PDF. Non è una firma elettronica certificata legalmente."), ("La firma è legalmente vincolante?", "Una firma visiva non ha lo stesso valore di una firma elettronica qualificata. Per documenti legali importanti, usa un servizio di firma certificata.")],
  },
  'ocr': {
    'fr': [("Qu'est-ce que l'OCR ?", "L'OCR (Reconnaissance Optique de Caractères) analyse les images de pages scannées et identifie le texte qu'elles contiennent, rendant le PDF consultable et copiable."), ("Quelles langues sont supportées par l'OCR ?", "FusionPDF supporte le français, l'anglais, l'espagnol, l'allemand, le portugais et l'italien pour la reconnaissance OCR.")],
    'en': [("What is OCR?", "OCR (Optical Character Recognition) analyzes images of scanned pages and identifies the text they contain, making the PDF searchable and copyable."), ("Which languages does OCR support?", "FusionPDF supports French, English, Spanish, German, Portuguese and Italian for OCR recognition.")],
    'es': [("¿Qué es el OCR?", "El OCR (Reconocimiento Óptico de Caracteres) analiza imágenes de páginas escaneadas e identifica el texto que contienen, haciendo el PDF buscable y copiable."), ("¿Qué idiomas soporta el OCR?", "FusionPDF soporta francés, inglés, español, alemán, portugués e italiano para el reconocimiento OCR.")],
    'de': [("Was ist OCR?", "OCR (Optische Zeichenerkennung) analysiert Bilder gescannter Seiten und identifiziert den darin enthaltenen Text, wodurch das PDF durchsuchbar und kopierbar wird."), ("Welche Sprachen unterstützt OCR?", "FusionPDF unterstützt Französisch, Englisch, Spanisch, Deutsch, Portugiesisch und Italienisch für die OCR-Erkennung.")],
    'pt': [("O que é OCR?", "O OCR (Reconhecimento Ótico de Caracteres) analisa imagens de páginas digitalizadas e identifica o texto que contêm, tornando o PDF pesquisável e copiável."), ("Que idiomas suporta o OCR?", "O FusionPDF suporta francês, inglês, espanhol, alemão, português e italiano para reconhecimento OCR.")],
    'it': [("Cos'è l'OCR?", "L'OCR (Riconoscimento Ottico dei Caratteri) analizza le immagini di pagine scansionate e identifica il testo che contengono, rendendo il PDF ricercabile e copiabile."), ("Quali lingue supporta l'OCR?", "FusionPDF supporta francese, inglese, spagnolo, tedesco, portoghese e italiano per il riconoscimento OCR.")],
  },
  'thumbnails': {
    'fr': [("Dans quel format les miniatures sont-elles exportées ?", "Les miniatures sont exportées en PNG haute qualité, une image par page du PDF."), ("Puis-je choisir la taille des miniatures ?", "Oui — vous pouvez définir la largeur des miniatures en pixels. La hauteur est calculée automatiquement pour conserver les proportions de la page.")],
    'en': [("What format are the thumbnails exported in?", "Thumbnails are exported as high-quality PNGs, one image per PDF page."), ("Can I choose the size of the thumbnails?", "Yes — you can set the thumbnail width in pixels. The height is calculated automatically to maintain the page proportions.")],
    'es': [("¿En qué formato se exportan las miniaturas?", "Las miniaturas se exportan como PNG de alta calidad, una imagen por página del PDF."), ("¿Puedo elegir el tamaño de las miniaturas?", "Sí — puedes establecer el ancho de las miniaturas en píxeles. La altura se calcula automáticamente para mantener las proporciones de la página.")],
    'de': [("In welchem Format werden die Thumbnails exportiert?", "Thumbnails werden als hochqualitative PNGs exportiert, ein Bild pro PDF-Seite."), ("Kann ich die Größe der Thumbnails wählen?", "Ja — Sie können die Thumbnail-Breite in Pixeln festlegen. Die Höhe wird automatisch berechnet, um die Seitenproportionen beizubehalten.")],
    'pt': [("Em que formato são exportadas as miniaturas?", "As miniaturas são exportadas como PNGs de alta qualidade, uma imagem por página do PDF."), ("Posso escolher o tamanho das miniaturas?", "Sim — pode definir a largura das miniaturas em píxeis. A altura é calculada automaticamente para manter as proporções da página.")],
    'it': [("In quale formato vengono esportate le miniature?", "Le miniature vengono esportate come PNG di alta qualità, un'immagine per pagina PDF."), ("Posso scegliere la dimensione delle miniature?", "Sì — puoi impostare la larghezza delle miniature in pixel. L'altezza viene calcolata automaticamente per mantenere le proporzioni della pagina.")],
  },
}

# ── Render function (raw JS string) ─────────────────────────────────────────
RENDER_JS = r"""
const FAQ_TITLES = {
  fr: "Questions fréquentes",
  en: "Frequently Asked Questions",
  es: "Preguntas frecuentes",
  de: "Häufige Fragen",
  pt: "Perguntas frequentes",
  it: "Domande frequenti"
};

function renderFAQ(toolId) {
  var container = document.getElementById('faqSection');
  if (!container) return;
  var lang = (typeof getLang === 'function') ? getLang() : 'en';
  var generic = FAQ_GENERIC[lang] || FAQ_GENERIC['en'] || [];
  var toolEntry = FAQ_TOOLS[toolId] || {};
  var toolFaqs = toolEntry[lang] || toolEntry['en'] || [];
  var allFaqs = generic.concat(toolFaqs);
  if (allFaqs.length === 0) return;
  var title = FAQ_TITLES[lang] || FAQ_TITLES['en'];
  var items = allFaqs.map(function(faq) {
    return '<details class="faq-item"><summary>' + faq.q + '</summary><p>' + faq.a + '</p></details>';
  }).join('');
  container.innerHTML = '<section class="faq-section"><div class="faq-inner"><h2 class="faq-title">' + title + '</h2><div class="faq-list">' + items + '</div></div></section>';
}

document.addEventListener('DOMContentLoaded', function() {
  var href = window.location.href;
  var m = href.match(/\/([^\/\?#]+)\.html/);
  if (m) renderFAQ(m[1]);

  // Re-render on language switch
  var _orig = window.switchLang;
  if (typeof _orig === 'function') {
    window.switchLang = function(l) {
      _orig(l);
      var m2 = window.location.href.match(/\/([^\/\?#]+)\.html/);
      if (m2) renderFAQ(m2[1]);
    };
  }
});
"""

# ── Convert Python data to JS-compatible structure ──────────────────────────
def pairs_to_list(pairs):
    return [{"q": q, "a": a} for q, a in pairs]

generic_js = {}
for lang, pairs in GENERIC.items():
    generic_js[lang] = pairs_to_list(pairs)

tools_js = {}
for tool, langs in TOOLS.items():
    tools_js[tool] = {}
    for lang, pairs in langs.items():
        tools_js[tool][lang] = pairs_to_list(pairs)

# ── Write js/faq.js ──────────────────────────────────────────────────────────
out_path = os.path.join(os.path.dirname(__file__), 'js', 'faq.js')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('// js/faq.js — Auto-generated FAQ translations. Do not edit manually.\n')
    f.write('const FAQ_GENERIC = ')
    f.write(json.dumps(generic_js, ensure_ascii=False, indent=2))
    f.write(';\n\n')
    f.write('const FAQ_TOOLS = ')
    f.write(json.dumps(tools_js, ensure_ascii=False, indent=2))
    f.write(';\n')
    f.write(RENDER_JS)
print(f'Written: {out_path}')

# ── Patch HTML tool pages ────────────────────────────────────────────────────
SKIP = {'index.html', '404.html', 'a-propos.html', 'cgu.html',
        'contact.html', 'faq.html', 'mentions-legales.html',
        'politique-confidentialite.html'}

html_dir = os.path.dirname(__file__)
patched = 0
for html_file in glob.glob(os.path.join(html_dir, '*.html')):
    name = os.path.basename(html_file)
    if name in SKIP:
        continue
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()

    changed = False

    # 1. Add faq.js script after lang.js
    if 'js/faq.js' not in content:
        content = content.replace(
            '<script src="js/lang.js"></script>',
            '<script src="js/lang.js"></script>\n<script src="js/faq.js"></script>'
        )
        changed = True

    # 2. Add faqSection div before related-tools section (or before footer if no related-tools)
    if 'id="faqSection"' not in content:
        if '<section class="related-tools">' in content:
            content = content.replace(
                '<section class="related-tools">',
                '<div id="faqSection"></div>\n<section class="related-tools">'
            )
        elif '<footer>' in content:
            content = content.replace(
                '<footer>',
                '<div id="faqSection"></div>\n<footer>'
            )
        changed = True

    if changed:
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
        patched += 1
        print(f'  Patched: {name}')

print(f'\nDone — patched {patched} HTML files.')
