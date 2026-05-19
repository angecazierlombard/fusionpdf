# inject-content.py — injects EN+FR SEO content sections into all tool pages
from pathlib import Path

BASE = Path(r'c:\Documents\pdf-tools')

def blk(h2, p1, h3a, p2, h3b, p3, h3c, p4):
    return {'h2': h2, 'p1': p1, 'h3a': h3a, 'p2': p2, 'h3b': h3b, 'p3': p3, 'h3c': h3c, 'p4': p4}

CONTENT = {
  'compress': {
    'en': blk(
      'Compress PDF Free Online — Reduce File Size Without Losing Quality',
      'FusionPDF\'s PDF compressor lets you reduce the file size of any PDF directly in your browser — no upload, no account, no waiting. Whether your PDF is 50 MB or 500 MB, compression happens instantly on your device using advanced optimization techniques that shrink the file while preserving readable text and clear images.',
      'How to Compress a PDF in Seconds',
      'Drop your PDF onto the upload area or click to select it from your device. Choose your compression level: light for near-original quality, balanced for a good size/quality ratio, or aggressive for the smallest possible file. Click Compress and download your optimized PDF immediately — the whole process takes under five seconds.',
      'When PDF Compression Is Useful',
      'Compressed PDFs are essential when emailing large documents, uploading files to online platforms with size limits, or sharing reports and presentations with clients. Students compressing thesis submissions, professionals sending contracts, and businesses distributing product catalogues all benefit from smaller files that load faster and take less storage space.',
      'Why Compress PDFs with FusionPDF',
      'Unlike cloud-based tools that upload your files to a server, FusionPDF compresses everything locally in your browser. Your documents stay completely private — no employee, no algorithm, no third party ever sees them. The tool is free, works on any device, and requires no sign-up or installation.',
    ),
    'fr': blk(
      'Compresser un PDF en ligne gratuitement — Réduire la taille sans perte de qualité',
      'L\'outil de compression de FusionPDF réduit le poids de vos fichiers PDF directement dans votre navigateur, sans upload, sans compte et sans attente. Que votre PDF fasse 10 Mo ou 200 Mo, la compression s\'effectue instantanément sur votre appareil grâce à des algorithmes d\'optimisation qui allègent le fichier tout en préservant la lisibilité du texte et la clarté des images.',
      'Comment compresser un PDF en quelques secondes',
      'Déposez votre PDF dans la zone de dépôt ou cliquez pour le sélectionner. Choisissez le niveau de compression : léger pour une qualité quasi-originale, équilibré pour un bon rapport taille/qualité, ou agressif pour le fichier le plus petit possible. Cliquez sur Compresser et téléchargez votre PDF optimisé immédiatement.',
      'Quand utiliser la compression PDF',
      'Un PDF compressé est indispensable pour l\'envoi par e-mail, le dépôt sur des plateformes avec limite de taille, ou le partage de rapports et présentations. Étudiants soumettant un mémoire, professionnels envoyant des contrats, entreprises distribuant des catalogues — tous profitent de fichiers plus légers qui se chargent plus vite.',
      'Pourquoi compresser avec FusionPDF',
      'Contrairement aux outils cloud qui envoient vos fichiers sur un serveur, FusionPDF compresse tout localement dans votre navigateur. Vos documents restent 100 % privés — aucun employé, aucun algorithme, aucun tiers ne les voit jamais. L\'outil est gratuit, fonctionne sur tous les appareils et ne requiert aucune inscription.',
    ),
  },

  'split': {
    'en': blk(
      'Split PDF Free Online — Extract Pages or Separate Every Page',
      'FusionPDF\'s PDF splitter lets you divide any PDF into separate files right in your browser. Extract a specific range of pages, pull out individual pages, or split every page into its own file — all without uploading anything to a server. Your document is processed locally, keeping your data completely private.',
      'How to Split a PDF',
      'Upload your PDF using the drop zone above. Select your split mode: extract a page range (e.g. pages 3 to 7), extract specific individual pages, or split every page into a separate file. Click Split and download a ZIP archive containing all the resulting PDF files. The entire operation runs in your browser in seconds.',
      'When to Split a PDF',
      'Splitting PDFs is useful when you need to share only part of a document — extracting the appendix from a report, separating invoices from a batch statement, pulling out specific chapters from an e-book, or isolating signature pages from a contract. It saves you from sharing confidential information that belongs to another page.',
      'Why Use FusionPDF to Split PDFs',
      'FusionPDF processes your file entirely in your browser using PDF-lib, a trusted open-source library. Nothing is sent over the internet. The tool is completely free, works on desktop and mobile, and requires no account or installation. Split files download instantly as individual PDFs or packaged in a ZIP.',
    ),
    'fr': blk(
      'Diviser un PDF en ligne gratuitement — Extraire des pages ou séparer chaque page',
      'L\'outil de division de FusionPDF vous permet de découper n\'importe quel PDF en fichiers séparés directement dans votre navigateur. Extrayez une plage de pages, des pages individuelles, ou séparez chaque page dans son propre fichier — sans rien envoyer sur un serveur. Tout est traité localement, vos données restent entièrement privées.',
      'Comment diviser un PDF',
      'Déposez votre PDF dans la zone de dépôt. Choisissez le mode : extraire une plage de pages (ex. pages 3 à 7), extraire des pages spécifiques, ou diviser chaque page en fichier séparé. Cliquez sur Diviser et téléchargez une archive ZIP contenant tous les PDF résultants. L\'opération s\'exécute en quelques secondes dans votre navigateur.',
      'Quand diviser un PDF',
      'Diviser un PDF est utile lorsque vous souhaitez partager seulement une partie d\'un document : extraire l\'annexe d\'un rapport, séparer des factures d\'un relevé groupé, isoler des chapitres d\'un livre, ou extraire des pages de signature d\'un contrat. Vous évitez ainsi de partager des informations confidentielles qui appartiennent à d\'autres pages.',
      'Pourquoi diviser avec FusionPDF',
      'FusionPDF traite votre fichier entièrement dans votre navigateur via PDF-lib, une bibliothèque open source fiable. Rien n\'est envoyé sur Internet. L\'outil est totalement gratuit, fonctionne sur ordinateur et mobile, et ne nécessite aucun compte ni installation.',
    ),
  },

  'rotate': {
    'en': blk(
      'Rotate PDF Pages Free Online — Fix Orientation in Seconds',
      'FusionPDF\'s PDF rotation tool lets you rotate individual pages or all pages of a PDF by 90, 180, or 270 degrees — directly in your browser. Fix upside-down scans, correct sideways pages, or adjust the orientation of a specific page without affecting the rest of the document.',
      'How to Rotate PDF Pages',
      'Drop your PDF into the upload area. A page-by-page preview will appear. Click the rotate button on any page to turn it 90 degrees clockwise, or select all pages and apply rotation to the entire document at once. Once you\'re happy with the orientation, click Save and download the corrected PDF instantly.',
      'When You Need to Rotate a PDF',
      'Rotated pages typically appear after scanning a physical document in the wrong orientation, converting a landscape presentation to PDF, or combining files from different sources. Rotating PDFs is also common when preparing documents for printing, adjusting scanned receipts, or correcting orientation errors in forms before submission.',
      'Why Rotate PDFs with FusionPDF',
      'FusionPDF rotates pages directly in your browser with no server upload required. Your files are never sent anywhere — all processing happens locally using PDF-lib. The tool is free and works on any device. You can rotate individual pages selectively or apply a uniform rotation to the entire document with one click.',
    ),
    'fr': blk(
      'Faire pivoter un PDF en ligne gratuitement — Corriger l\'orientation en quelques secondes',
      'L\'outil de rotation de FusionPDF vous permet de faire pivoter des pages individuelles ou l\'ensemble d\'un PDF de 90, 180 ou 270 degrés, directement dans votre navigateur. Corrigez des scans à l\'envers, redressez des pages en mode paysage, ou ajustez l\'orientation d\'une page spécifique sans toucher au reste du document.',
      'Comment faire pivoter des pages PDF',
      'Déposez votre PDF dans la zone de dépôt. Un aperçu page par page s\'affiche. Cliquez sur le bouton de rotation d\'une page pour la tourner de 90° dans le sens horaire, ou sélectionnez toutes les pages pour une rotation globale. Une fois satisfait, cliquez sur Enregistrer et téléchargez le PDF corrigé immédiatement.',
      'Quand faire pivoter un PDF',
      'Les pages mal orientées apparaissent souvent après la numérisation d\'un document dans le mauvais sens, la conversion d\'une présentation en mode paysage, ou la fusion de fichiers de sources différentes. La rotation est aussi utile pour préparer des documents à l\'impression, corriger des reçus scannés ou redresser des formulaires avant soumission.',
      'Pourquoi utiliser FusionPDF pour la rotation',
      'FusionPDF effectue la rotation directement dans votre navigateur, sans envoyer aucun fichier sur un serveur. Tout est traité localement via PDF-lib. L\'outil est gratuit et fonctionne sur tous les appareils. Vous pouvez faire pivoter des pages individuellement ou appliquer une rotation uniforme à l\'ensemble du document en un clic.',
    ),
  },

  'crop': {
    'en': blk(
      'Crop PDF Pages Free Online — Trim Margins and Resize the Visible Area',
      'FusionPDF\'s PDF cropping tool lets you trim the visible area of your PDF pages directly in your browser. Remove unwanted white borders, cut out unnecessary margins, or zoom in on a specific region of a page — without uploading your file to any server. Processing is instant and completely local.',
      'How to Crop a PDF',
      'Upload your PDF and use the crop controls to define the margins to remove from each side: top, bottom, left, and right. Apply the crop to all pages at once or configure it per page. Preview the result before downloading. Click Crop and your trimmed PDF downloads immediately.',
      'When Cropping a PDF Is Useful',
      'Cropping is useful when scanned documents have thick borders that waste space, when a PDF has large white margins that make reading uncomfortable, or when you need to extract a specific region of a technical diagram or map. It also helps when preparing documents for printing with specific paper dimensions.',
      'Why Crop PDFs with FusionPDF',
      'All cropping happens in your browser — your file never leaves your device. FusionPDF uses PDF-lib to adjust the media box of each page locally, with no server processing and no data transfer. The tool is free, requires no account, and works on desktop and mobile browsers without any installation.',
    ),
    'fr': blk(
      'Rogner un PDF en ligne gratuitement — Supprimer les marges et redimensionner la zone visible',
      'L\'outil de rognage de FusionPDF vous permet de réduire la zone visible de vos pages PDF directement dans votre navigateur. Supprimez les bordures blanches inutiles, coupez les marges excessives, ou focalisez sur une région précise d\'une page — sans envoyer votre fichier sur aucun serveur. Le traitement est instantané et entièrement local.',
      'Comment rogner un PDF',
      'Importez votre PDF et utilisez les contrôles de rognage pour définir les marges à supprimer de chaque côté : haut, bas, gauche, droite. Appliquez le rognage à toutes les pages en même temps ou configurez-le page par page. Prévisualisez le résultat avant de télécharger votre PDF rogné.',
      'Quand rogner un PDF est utile',
      'Le rognage est utile lorsque des documents scannés ont de larges bordures qui gaspillent de l\'espace, quand un PDF a des marges blanches qui rendent la lecture inconfortable, ou quand vous souhaitez extraire une zone précise d\'un schéma ou d\'une carte. Il aide aussi à préparer des documents pour l\'impression sur un format papier spécifique.',
      'Pourquoi rogner avec FusionPDF',
      'Tout le traitement s\'effectue dans votre navigateur — votre fichier ne quitte jamais votre appareil. FusionPDF utilise PDF-lib pour ajuster la media box de chaque page localement, sans traitement serveur. L\'outil est gratuit, ne requiert aucun compte et fonctionne sur ordinateur et mobile sans installation.',
    ),
  },

  'crop-margins': {
    'en': blk(
      'Remove PDF Margins Free Online — Auto-Crop White Space Around Content',
      'FusionPDF\'s margin removal tool automatically detects and crops the white space around the content of each PDF page. Instead of manually adjusting each margin, the tool analyzes the actual content area and trims the page to fit — saving time when cleaning up scanned documents or exported reports.',
      'How to Remove PDF Margins',
      'Drop your PDF into the upload area. The tool scans each page to detect the content boundaries and calculates the optimal crop for each one. You can adjust the padding around the detected content before applying. Click Remove Margins and download your cleaned PDF with tighter, more consistent margins throughout.',
      'When to Remove PDF Margins',
      'Auto margin removal is ideal for scanned books or articles with inconsistent borders, exported reports with large padding added by the source application, or academic papers where narrow printable areas need to be maximized. It also improves readability when displaying PDFs on smaller screens or e-readers.',
      'Why Use FusionPDF for Margin Removal',
      'The entire operation runs locally in your browser — your PDF is never uploaded to a server. FusionPDF analyzes and crops each page using PDF-lib and canvas-based content detection. The tool is free, requires no account, and processes multi-page documents just as easily as single-page ones.',
    ),
    'fr': blk(
      'Supprimer les marges d\'un PDF en ligne — Rognage automatique des espaces blancs',
      'L\'outil de suppression de marges de FusionPDF détecte et coupe automatiquement les espaces blancs autour du contenu de chaque page PDF. Au lieu d\'ajuster manuellement chaque marge, l\'outil analyse la zone de contenu réelle et rogne la page pour l\'ajuster — idéal pour nettoyer des documents scannés ou des rapports exportés.',
      'Comment supprimer les marges d\'un PDF',
      'Déposez votre PDF dans la zone de dépôt. L\'outil analyse chaque page pour détecter les limites du contenu et calcule le rognage optimal. Vous pouvez ajuster le padding autour du contenu détecté avant d\'appliquer. Cliquez sur Supprimer les marges et téléchargez votre PDF avec des marges plus uniformes.',
      'Quand supprimer les marges PDF',
      'La suppression automatique des marges est idéale pour les livres ou articles scannés avec des bordures irrégulières, les rapports exportés avec un grand padding ajouté par l\'application source, ou les documents académiques où la zone imprimable doit être maximisée. Cela améliore aussi la lisibilité sur les petits écrans et les liseuses.',
      'Pourquoi utiliser FusionPDF pour les marges',
      'L\'opération s\'effectue entièrement dans votre navigateur — votre PDF n\'est jamais envoyé sur un serveur. FusionPDF analyse et rogne chaque page via PDF-lib et la détection de contenu par canvas. L\'outil est gratuit, ne requiert aucun compte et traite les documents multi-pages aussi facilement que les fichiers d\'une seule page.',
    ),
  },

  'delete-pages': {
    'en': blk(
      'Delete PDF Pages Free Online — Remove Unwanted Pages Instantly',
      'FusionPDF\'s page deletion tool lets you remove one or more pages from any PDF directly in your browser. Select the pages you want to delete, preview the result, and download the cleaned PDF in seconds. No upload, no account, no waiting — everything runs locally on your device.',
      'How to Delete Pages from a PDF',
      'Drop your PDF into the upload area. A thumbnail preview of all pages appears. Click the pages you want to remove — they are highlighted for removal. You can also type specific page numbers or ranges. Click Delete Pages and your PDF downloads immediately with the selected pages removed.',
      'When to Delete PDF Pages',
      'Deleting pages is useful when a PDF contains cover pages you don\'t need, blank filler pages between sections, confidential appendices before sharing with external parties, or duplicate pages introduced during scanning. It\'s also handy for trimming downloaded reports to only the relevant sections.',
      'Why Delete PDF Pages with FusionPDF',
      'FusionPDF processes your file entirely in the browser — nothing is ever sent to a server. Using PDF-lib, pages are removed from the document structure without re-encoding any content, preserving the quality of all remaining pages. The tool is free, instant, and works on any device without installation.',
    ),
    'fr': blk(
      'Supprimer des pages d\'un PDF en ligne gratuitement — Effacer des pages en quelques secondes',
      'L\'outil de suppression de pages de FusionPDF vous permet de retirer une ou plusieurs pages de n\'importe quel PDF directement dans votre navigateur. Sélectionnez les pages à supprimer, prévisualisez le résultat et téléchargez le PDF nettoyé en quelques secondes. Aucun upload, aucun compte, aucune attente.',
      'Comment supprimer des pages d\'un PDF',
      'Déposez votre PDF dans la zone de dépôt. Un aperçu miniature de toutes les pages s\'affiche. Cliquez sur les pages à supprimer — elles sont surlignées. Vous pouvez aussi saisir des numéros ou plages de pages. Cliquez sur Supprimer les pages et votre PDF se télécharge immédiatement sans les pages sélectionnées.',
      'Quand supprimer des pages PDF',
      'La suppression de pages est utile lorsqu\'un PDF contient des pages de garde inutiles, des pages blanches entre sections, des annexes confidentielles avant partage externe, ou des pages dupliquées lors de la numérisation. C\'est aussi pratique pour alléger des rapports téléchargés en ne conservant que les sections pertinentes.',
      'Pourquoi utiliser FusionPDF pour supprimer des pages',
      'FusionPDF traite votre fichier entièrement dans le navigateur — rien n\'est jamais envoyé sur un serveur. Via PDF-lib, les pages sont retirées de la structure du document sans réencodage, préservant la qualité de toutes les pages restantes. L\'outil est gratuit, instantané et fonctionne sur tous les appareils.',
    ),
  },

  'duplicate-pages': {
    'en': blk(
      'Duplicate PDF Pages Free Online — Copy Pages Within a PDF Instantly',
      'FusionPDF\'s page duplication tool lets you copy one or more pages within a PDF and insert the duplicates at any position in the document. All processing happens in your browser — no file is ever uploaded to a server, keeping your documents private and the operation instant.',
      'How to Duplicate PDF Pages',
      'Upload your PDF using the drop zone. Select the pages you want to duplicate by clicking their thumbnails or entering page numbers. Choose where to insert the copies — after the original pages, at the end, or at a specific position. Click Duplicate and download the updated PDF immediately.',
      'When to Duplicate PDF Pages',
      'Duplicating pages is useful when creating forms that need repeated sections, producing handouts where one slide appears multiple times, building templates with repeated header or footer pages, or preparing documents for binding where certain pages must appear twice for layout reasons.',
      'Why Use FusionPDF to Duplicate Pages',
      'FusionPDF handles duplication entirely in the browser without any server communication. PDF-lib copies page content, annotations, and media boxes accurately. The tool is free, works on desktop and mobile, and requires no account or installation. Duplicated pages maintain full original quality.',
    ),
    'fr': blk(
      'Dupliquer des pages PDF en ligne gratuitement — Copier des pages en un instant',
      'L\'outil de duplication de FusionPDF vous permet de copier une ou plusieurs pages dans un PDF et d\'insérer les copies à n\'importe quelle position dans le document. Tout est traité dans votre navigateur — aucun fichier n\'est jamais envoyé sur un serveur, garantissant la confidentialité et la rapidité.',
      'Comment dupliquer des pages PDF',
      'Importez votre PDF dans la zone de dépôt. Sélectionnez les pages à dupliquer en cliquant sur leurs miniatures ou en saisissant leurs numéros. Choisissez où insérer les copies : après les pages originales, à la fin, ou à une position spécifique. Cliquez sur Dupliquer et téléchargez le PDF mis à jour.',
      'Quand dupliquer des pages PDF',
      'La duplication est utile pour créer des formulaires avec des sections répétées, produire des supports où une même diapositive apparaît plusieurs fois, construire des modèles avec des pages d\'en-tête répétées, ou préparer des documents à relier où certaines pages doivent figurer deux fois pour des raisons de mise en page.',
      'Pourquoi utiliser FusionPDF pour dupliquer',
      'FusionPDF gère la duplication entièrement dans le navigateur sans communication serveur. PDF-lib copie avec précision le contenu, les annotations et les media boxes. L\'outil est gratuit, fonctionne sur ordinateur et mobile, et ne requiert aucun compte ni installation. Les pages dupliquées conservent leur qualité d\'origine.',
    ),
  },

  'extract-text': {
    'en': blk(
      'Extract Text from PDF Free Online — Copy PDF Content Instantly',
      'FusionPDF\'s text extraction tool reads the text layer of any PDF and exports it as a plain text file — directly in your browser. No upload, no OCR required for standard PDFs. Get the raw text content of any document in seconds, ready to paste, search, or reuse.',
      'How to Extract Text from a PDF',
      'Drop your PDF into the upload area. The tool reads the text layer embedded in the PDF structure — the same text you see when you copy-paste from a PDF viewer. Click Extract Text and a .txt file downloads immediately containing all the text from every page, in reading order.',
      'When to Extract PDF Text',
      'Text extraction is useful when you need to copy large amounts of text from a PDF without selecting it manually, feed document content into another application, run a word count or keyword analysis, translate the text in a translation tool, or archive the textual content of a document separately from its layout.',
      'Why Extract Text with FusionPDF',
      'The extraction runs entirely in your browser using PDF.js — no server receives your file. The tool is completely free, requires no account, and works on any device. For scanned PDFs without a text layer, use the OCR tool to first recognize the text before extraction.',
    ),
    'fr': blk(
      'Extraire le texte d\'un PDF en ligne gratuitement — Copier le contenu PDF en quelques secondes',
      'L\'outil d\'extraction de texte de FusionPDF lit la couche texte de n\'importe quel PDF et l\'exporte en fichier texte brut, directement dans votre navigateur. Aucun upload, aucune OCR nécessaire pour les PDF standards. Obtenez le contenu textuel brut de n\'importe quel document en quelques secondes.',
      'Comment extraire le texte d\'un PDF',
      'Déposez votre PDF dans la zone de dépôt. L\'outil lit la couche texte intégrée dans la structure PDF — le même texte que vous obtenez en faisant un copier-coller depuis un lecteur PDF. Cliquez sur Extraire le texte et un fichier .txt se télécharge immédiatement avec tout le texte de chaque page, dans l\'ordre de lecture.',
      'Quand extraire le texte d\'un PDF',
      'L\'extraction est utile pour copier de grandes quantités de texte sans sélection manuelle, alimenter une autre application avec le contenu du document, effectuer un comptage de mots ou une analyse de mots-clés, traduire le texte, ou archiver le contenu textuel d\'un document séparément de sa mise en page.',
      'Pourquoi extraire avec FusionPDF',
      'L\'extraction s\'effectue entièrement dans votre navigateur via PDF.js — aucun serveur ne reçoit votre fichier. L\'outil est totalement gratuit, ne requiert aucun compte et fonctionne sur tous les appareils. Pour les PDF scannés sans couche texte, utilisez l\'outil OCR pour reconnaître d\'abord le texte.',
    ),
  },

  'flatten-forms': {
    'en': blk(
      'Flatten PDF Forms Free Online — Convert Interactive Fields to Static Text',
      'FusionPDF\'s form flattening tool merges all interactive form fields into the static content of a PDF, making the document non-editable. Form field values become permanent text on the page — ideal for archiving completed forms or sending finalized documents that cannot be modified.',
      'How to Flatten a PDF Form',
      'Drop your filled PDF form into the upload area. The tool detects all form fields — text inputs, checkboxes, dropdowns, radio buttons — and renders their current values as static content embedded directly in the page. Click Flatten and download the locked PDF with all fields permanently filled.',
      'When to Flatten PDF Forms',
      'Flattening is useful when you\'ve completed a form and want to prevent further editing before sharing, when submitting official documents that must be non-modifiable, when archiving filled forms for long-term storage, or when sending a contract where the signed values must remain locked and visible to all viewers.',
      'Why Flatten PDF Forms with FusionPDF',
      'FusionPDF flattens forms entirely in your browser — the form data never leaves your device. PDF-lib renders each field\'s value into the page content directly. The tool is free, instant, and works without any account or installation. All common field types are supported including signatures.',
    ),
    'fr': blk(
      'Aplatir un formulaire PDF en ligne gratuitement — Convertir les champs interactifs en texte statique',
      'L\'outil d\'aplatissement de FusionPDF fusionne tous les champs de formulaire interactifs dans le contenu statique d\'un PDF, rendant le document non modifiable. Les valeurs des champs deviennent du texte permanent sur la page — idéal pour archiver des formulaires remplis ou envoyer des documents finalisés.',
      'Comment aplatir un formulaire PDF',
      'Déposez votre formulaire PDF rempli dans la zone de dépôt. L\'outil détecte tous les champs de formulaire — zones de texte, cases à cocher, menus déroulants, boutons radio — et transforme leurs valeurs actuelles en contenu statique intégré dans la page. Cliquez sur Aplatir et téléchargez le PDF verrouillé.',
      'Quand aplatir un formulaire PDF',
      'L\'aplatissement est utile lorsque vous avez rempli un formulaire et souhaitez empêcher toute modification avant de le partager, lors de la soumission de documents officiels non modifiables, pour l\'archivage de formulaires remplis, ou lors de l\'envoi d\'un contrat dont les valeurs signées doivent rester verrouillées.',
      'Pourquoi aplatir avec FusionPDF',
      'FusionPDF aplatit les formulaires entièrement dans votre navigateur — les données ne quittent jamais votre appareil. PDF-lib intègre la valeur de chaque champ directement dans le contenu de la page. L\'outil est gratuit, instantané et fonctionne sans compte ni installation. Tous les types de champs courants sont pris en charge.',
    ),
  },

  'header-footer': {
    'en': blk(
      'Add Header and Footer to PDF Free Online — Customize Text on Every Page',
      'FusionPDF\'s header and footer tool lets you add custom text to the top and bottom of every page in a PDF, directly in your browser. Add document titles, page numbers, dates, company names, or any text you need — formatted and positioned exactly where you want, without any server upload.',
      'How to Add a Header or Footer to a PDF',
      'Upload your PDF and type the text you want in the header and footer fields. Choose font size, alignment (left, center, right), and margin from the edge. Use variables like {page} for page numbers or {date} for today\'s date. Click Apply and download your PDF with the header and footer stamped on every page.',
      'When Headers and Footers Are Useful',
      'Headers and footers are essential for professional documents: adding a company name and logo placeholder to reports, stamping page numbers on multi-page contracts, marking drafts with "CONFIDENTIAL" or "DRAFT", including dates on version-controlled documents, or branding content before distribution.',
      'Why Use FusionPDF for Headers and Footers',
      'Everything runs in your browser — your PDF is never uploaded anywhere. FusionPDF uses jsPDF and PDF-lib to render text directly onto each page without re-encoding the document. The tool is free, works on all devices, and requires no account. Multiple font sizes and alignment options give you precise control.',
    ),
    'fr': blk(
      'Ajouter un en-tête et un pied de page à un PDF en ligne gratuitement',
      'L\'outil d\'en-tête et pied de page de FusionPDF vous permet d\'ajouter du texte personnalisé en haut et en bas de chaque page d\'un PDF, directement dans votre navigateur. Ajoutez des titres, numéros de page, dates, noms d\'entreprise ou tout autre texte — formaté et positionné exactement où vous le souhaitez.',
      'Comment ajouter un en-tête ou pied de page à un PDF',
      'Importez votre PDF et saisissez le texte souhaité dans les champs d\'en-tête et de pied de page. Choisissez la taille de police, l\'alignement (gauche, centre, droite) et la marge. Utilisez des variables comme {page} pour les numéros de page ou {date} pour la date du jour. Cliquez sur Appliquer et téléchargez votre PDF.',
      'Quand les en-têtes et pieds de page sont utiles',
      'Les en-têtes et pieds de page sont essentiels pour les documents professionnels : ajouter un nom d\'entreprise sur des rapports, tamponner les numéros de page sur des contrats, marquer les brouillons avec "CONFIDENTIEL" ou "DRAFT", inclure des dates sur des documents versionnés, ou apposer une marque avant distribution.',
      'Pourquoi utiliser FusionPDF pour les en-têtes et pieds de page',
      'Tout s\'effectue dans votre navigateur — votre PDF n\'est jamais envoyé. FusionPDF utilise jsPDF et PDF-lib pour rendre le texte directement sur chaque page sans réencodage. L\'outil est gratuit, fonctionne sur tous les appareils et ne requiert aucun compte. Plusieurs tailles de police et alignements pour un contrôle précis.',
    ),
  },

  'interleave': {
    'en': blk(
      'Interleave PDF Pages Free Online — Merge Two PDFs in Alternating Order',
      'FusionPDF\'s interleave tool merges two PDF files by alternating their pages: page 1 from file A, page 1 from file B, page 2 from file A, page 2 from file B, and so on. This is ideal for combining double-sided scans or assembling documents that were processed in two separate batches.',
      'How to Interleave Two PDFs',
      'Drop your two PDF files into the respective upload areas — File A and File B. The tool will interleave them page by page in order. If one file has more pages, the remaining pages are appended at the end. Click Interleave and download the combined PDF with alternating pages from both files.',
      'When to Interleave PDF Pages',
      'Interleaving is essential when you scan a double-sided document on a single-sided scanner: you scan all front pages first (file A) and all back pages in reverse (file B), then interleave to reconstruct the correct page order. It\'s also useful for assembling bilingual documents or alternating question-answer page layouts.',
      'Why Interleave PDFs with FusionPDF',
      'The interleave operation runs entirely in your browser with no server upload. PDF-lib merges the pages locally, preserving all content and annotations. The tool is free, works on any device, and handles documents of different lengths. Download the result instantly with correct alternating page order.',
    ),
    'fr': blk(
      'Interfolier des pages PDF en ligne gratuitement — Fusionner deux PDF en alternance',
      'L\'outil d\'interfoliation de FusionPDF fusionne deux fichiers PDF en alternant leurs pages : page 1 du fichier A, page 1 du fichier B, page 2 du fichier A, page 2 du fichier B, etc. Idéal pour combiner des scans recto-verso ou assembler des documents traités en deux lots séparés.',
      'Comment interfolier deux PDF',
      'Déposez vos deux fichiers PDF dans les zones de dépôt respectives — Fichier A et Fichier B. L\'outil les interfolie page par page dans l\'ordre. Si un fichier a plus de pages, les pages restantes sont ajoutées à la fin. Cliquez sur Interfolier et téléchargez le PDF combiné avec les pages alternées.',
      'Quand interfolier des pages PDF',
      'L\'interfoliation est essentielle lorsque vous numérisez un document recto-verso sur un scanner simple face : vous scannez d\'abord toutes les pages recto (fichier A) puis toutes les pages verso dans l\'ordre inverse (fichier B), puis vous interfoliez pour reconstituer l\'ordre correct. Utile aussi pour les documents bilingues ou les mises en page question-réponse.',
      'Pourquoi interfolier avec FusionPDF',
      'L\'interfoliation s\'effectue entièrement dans votre navigateur sans upload serveur. PDF-lib fusionne les pages localement en préservant le contenu et les annotations. L\'outil est gratuit, fonctionne sur tous les appareils et gère des documents de longueurs différentes. Téléchargez le résultat instantanément.',
    ),
  },

  'redact': {
    'en': blk(
      'Redact PDF Free Online — Permanently Black Out Sensitive Text and Images',
      'FusionPDF\'s redaction tool lets you permanently black out sensitive information in PDF pages — names, addresses, financial figures, personal identifiers, or any content that must not be visible. Redacted areas are replaced with solid black blocks that cannot be removed or revealed, even in the raw PDF file.',
      'How to Redact a PDF',
      'Upload your PDF and use the redaction tool to draw black boxes over the content you want to hide. You can add as many redaction boxes as needed across any page. Once you\'ve marked all sensitive areas, click Apply Redactions. The tool permanently removes the underlying content and replaces it with opaque black rectangles.',
      'When to Redact a PDF',
      'Redaction is required when sharing legal documents that contain third-party personal data, distributing medical records with patient identifiers, sending financial reports with confidential figures, complying with GDPR or HIPAA data minimization requirements, or preparing documents for public disclosure under freedom of information requests.',
      'Why Redact PDFs with FusionPDF',
      'FusionPDF\'s redaction is permanent — unlike simply drawing a black shape on top, the underlying text and image data is actually removed from the PDF structure. All processing happens in your browser, so the original content never reaches a server. The tool is free, requires no account, and works on any device.',
    ),
    'fr': blk(
      'Caviarder un PDF en ligne gratuitement — Masquer définitivement les informations sensibles',
      'L\'outil de caviardage de FusionPDF vous permet de masquer définitivement les informations sensibles dans les pages PDF — noms, adresses, données financières, identifiants personnels, ou tout contenu qui ne doit pas être visible. Les zones caviardées sont remplacées par des blocs noirs solides impossibles à supprimer ou révéler.',
      'Comment caviarder un PDF',
      'Importez votre PDF et utilisez l\'outil de caviardage pour dessiner des rectangles noirs sur le contenu à masquer. Vous pouvez ajouter autant de zones que nécessaire sur n\'importe quelle page. Une fois toutes les zones sensibles marquées, cliquez sur Appliquer les caviardages. Le contenu sous-jacent est définitivement supprimé.',
      'Quand caviarder un PDF',
      'Le caviardage est nécessaire pour partager des documents juridiques contenant des données personnelles de tiers, diffuser des dossiers médicaux avec des identifiants de patients, envoyer des rapports financiers avec des chiffres confidentiels, respecter le RGPD ou l\'obligation de minimisation des données, ou préparer des documents pour divulgation publique.',
      'Pourquoi caviarder avec FusionPDF',
      'Le caviardage de FusionPDF est permanent — contrairement à un simple dessin de forme noire par-dessus, le texte et les données d\'image sous-jacents sont réellement supprimés de la structure PDF. Tout le traitement s\'effectue dans votre navigateur, le contenu original n\'atteignant jamais un serveur. L\'outil est gratuit et ne requiert aucun compte.',
    ),
  },

  'remove-annotations': {
    'en': blk(
      'Remove PDF Annotations Free Online — Delete Comments, Highlights and Markups',
      'FusionPDF\'s annotation removal tool strips all annotations from a PDF in one click — comments, highlights, underlines, sticky notes, freehand drawings, and stamps. The result is a clean document showing only the original page content, with no markups visible to recipients.',
      'How to Remove PDF Annotations',
      'Drop your PDF into the upload area. The tool detects all annotation types present in the document and removes them from every page. You can choose to remove all annotations at once or filter by type. Click Remove Annotations and download the clean PDF with the original page content fully intact.',
      'When to Remove PDF Annotations',
      'Removing annotations is useful before sharing a final document reviewed with tracked changes you don\'t want visible, cleaning up a PDF that was used for internal review before sending to a client, or stripping metadata-rich annotation data from a document before public distribution for privacy reasons.',
      'Why Use FusionPDF to Remove Annotations',
      'All processing runs in your browser with PDF-lib — your annotated document never leaves your device. The tool removes annotations from the PDF structure without affecting the underlying page content, fonts, or images. It is free, requires no sign-up, and works on any device instantly.',
    ),
    'fr': blk(
      'Supprimer les annotations PDF en ligne gratuitement — Effacer les commentaires et surlignages',
      'L\'outil de suppression d\'annotations de FusionPDF retire toutes les annotations d\'un PDF en un clic — commentaires, surlignages, soulignements, notes adhésives, dessins à main levée et tampons. Le résultat est un document propre affichant uniquement le contenu original de la page, sans aucun marquage visible.',
      'Comment supprimer les annotations PDF',
      'Déposez votre PDF dans la zone de dépôt. L\'outil détecte tous les types d\'annotations présents et les supprime de chaque page. Vous pouvez choisir de tout supprimer d\'un coup ou filtrer par type. Cliquez sur Supprimer les annotations et téléchargez le PDF propre avec le contenu de page intact.',
      'Quand supprimer les annotations PDF',
      'La suppression d\'annotations est utile avant de partager un document final revu avec des modifications suivies que vous ne souhaitez pas rendre visibles, pour nettoyer un PDF utilisé en révision interne avant envoi à un client, ou pour retirer des données d\'annotation riches en métadonnées avant une distribution publique.',
      'Pourquoi utiliser FusionPDF pour les annotations',
      'Tout le traitement s\'effectue dans votre navigateur via PDF-lib — votre document annoté ne quitte jamais votre appareil. L\'outil supprime les annotations de la structure PDF sans affecter le contenu, les polices ou les images sous-jacentes. Gratuit, sans inscription, fonctionne sur tous les appareils.',
    ),
  },

  'remove-metadata': {
    'en': blk(
      'Remove PDF Metadata Free Online — Strip Author, Title and Hidden Data',
      'FusionPDF\'s metadata removal tool wipes all metadata fields from a PDF: author name, creation date, modification date, software used, company name, and any custom properties. The result is a clean PDF with no hidden information that could identify you, your organization, or the tools you used.',
      'How to Remove PDF Metadata',
      'Drop your PDF into the upload area. The tool reads and displays the current metadata fields embedded in the document. Click Remove Metadata and a new PDF downloads with all metadata fields cleared. The page content, fonts, images, and structure of the document are completely unchanged.',
      'When to Remove PDF Metadata',
      'Metadata removal is important before sharing documents publicly or with external parties who should not know internal details, when distributing files that might reveal your name, company, or software used to competitors, when preparing documents for anonymous submission, or when complying with privacy policies that require data minimization.',
      'Why Remove PDF Metadata with FusionPDF',
      'The entire operation runs in your browser — your PDF is never sent to a server. FusionPDF uses PDF-lib to clear the document\'s XMP and DocInfo metadata fields while leaving all page content intact. The tool is free, requires no account, and processes files of any size instantly.',
    ),
    'fr': blk(
      'Supprimer les métadonnées PDF en ligne gratuitement — Effacer auteur, titre et données cachées',
      'L\'outil de suppression de métadonnées de FusionPDF efface tous les champs de métadonnées d\'un PDF : nom de l\'auteur, dates de création et modification, logiciel utilisé, nom d\'entreprise et propriétés personnalisées. Le résultat est un PDF propre sans aucune information cachée pouvant vous identifier.',
      'Comment supprimer les métadonnées PDF',
      'Déposez votre PDF dans la zone de dépôt. L\'outil lit et affiche les champs de métadonnées actuels intégrés dans le document. Cliquez sur Supprimer les métadonnées et un nouveau PDF se télécharge avec tous les champs effacés. Le contenu, les polices, les images et la structure du document restent intacts.',
      'Quand supprimer les métadonnées PDF',
      'La suppression des métadonnées est importante avant de partager des documents publiquement avec des parties externes, lors de la distribution de fichiers qui pourraient révéler votre nom ou logiciel à des concurrents, pour préparer des soumissions anonymes, ou pour respecter des politiques de confidentialité exigeant la minimisation des données.',
      'Pourquoi supprimer les métadonnées avec FusionPDF',
      'L\'opération s\'effectue dans votre navigateur — votre PDF n\'est jamais envoyé sur un serveur. FusionPDF utilise PDF-lib pour effacer les champs XMP et DocInfo tout en laissant le contenu de page intact. L\'outil est gratuit, ne requiert aucun compte et traite les fichiers de toute taille instantanément.',
    ),
  },

  'reorder': {
    'en': blk(
      'Reorder PDF Pages Free Online — Drag and Drop to Rearrange Any Page',
      'FusionPDF\'s page reordering tool lets you rearrange the pages of any PDF in any order directly in your browser. Drag and drop page thumbnails to reorganize the document, move pages to any position, and download the reordered PDF instantly — with no file upload to any server.',
      'How to Reorder PDF Pages',
      'Drop your PDF into the upload area. A visual grid of page thumbnails appears. Drag any page thumbnail to a new position to rearrange the order. You can also use arrow buttons to move pages one step at a time. Once the order is correct, click Save Order and download your reordered PDF immediately.',
      'When to Reorder PDF Pages',
      'Reordering is useful when you receive a PDF with pages in the wrong sequence, when merging documents results in a disordered page flow, when you want to move an executive summary to the front, when preparing a presentation with slides in a different order, or when reorganizing a scanned document after scanning pages out of sequence.',
      'Why Reorder PDFs with FusionPDF',
      'FusionPDF reorders pages entirely in your browser using PDF-lib — your file is never uploaded to a server. The drag-and-drop interface makes it easy to reorganize even long documents quickly. The tool is free, works on desktop and tablet, and preserves all page content and formatting exactly as-is.',
    ),
    'fr': blk(
      'Réorganiser les pages PDF en ligne gratuitement — Glisser-déposer pour réordonner',
      'L\'outil de réorganisation de FusionPDF vous permet de reclasser les pages de n\'importe quel PDF dans n\'importe quel ordre, directement dans votre navigateur. Glissez-déposez les miniatures pour réorganiser le document, déplacez les pages vers n\'importe quelle position et téléchargez le PDF réordonné instantanément.',
      'Comment réorganiser les pages PDF',
      'Déposez votre PDF dans la zone de dépôt. Une grille de miniatures apparaît. Glissez n\'importe quelle miniature vers une nouvelle position pour changer l\'ordre. Vous pouvez aussi utiliser les boutons fléchés pour déplacer les pages pas à pas. Une fois l\'ordre correct, cliquez sur Enregistrer et téléchargez votre PDF réorganisé.',
      'Quand réorganiser les pages PDF',
      'La réorganisation est utile lorsque vous recevez un PDF avec des pages dans le mauvais ordre, lorsque la fusion de documents produit un flux de pages désordonné, pour déplacer un résumé exécutif en début de document, préparer une présentation avec des diapositives dans un ordre différent, ou corriger un document scanné hors séquence.',
      'Pourquoi réorganiser avec FusionPDF',
      'FusionPDF réorganise les pages entièrement dans votre navigateur via PDF-lib — votre fichier n\'est jamais envoyé sur un serveur. L\'interface glisser-déposer facilite la réorganisation même de longs documents rapidement. L\'outil est gratuit, fonctionne sur ordinateur et tablette, et préserve tout le contenu et la mise en forme.',
    ),
  },

  'repair': {
    'en': blk(
      'Repair PDF Free Online — Fix Corrupted or Damaged PDF Files',
      'FusionPDF\'s PDF repair tool attempts to recover and rebuild corrupted, damaged, or partially unreadable PDF files directly in your browser. By re-parsing the PDF structure and reconstructing recoverable content, it can often restore a file that other viewers refuse to open — without any server upload.',
      'How to Repair a PDF',
      'Drop your damaged PDF into the upload area. The tool analyzes the file structure, identifies errors or corruption, and attempts to rebuild a clean, valid PDF from the recoverable content. Click Repair and download the restored file. Results depend on the extent of corruption — severe damage may result in partial recovery.',
      'When to Repair a PDF',
      'PDF repair is useful when a file fails to open in Adobe Acrobat or other PDF viewers, when a downloaded PDF is truncated or partially complete, when a PDF saved over an unstable connection is unreadable, or when a document stored on a damaged drive shows errors when opened.',
      'Why Use FusionPDF for PDF Repair',
      'FusionPDF attempts repair entirely in the browser using PDF.js and PDF-lib for structure parsing and reconstruction — your file never leaves your device. The tool is free, requires no account, and works without installation. While it cannot recover all damage, it successfully fixes many common corruption patterns.',
    ),
    'fr': blk(
      'Réparer un PDF en ligne gratuitement — Corriger les fichiers PDF corrompus ou endommagés',
      'L\'outil de réparation de FusionPDF tente de récupérer et reconstruire les fichiers PDF corrompus, endommagés ou partiellement illisibles, directement dans votre navigateur. En réanalysant la structure PDF et reconstruisant le contenu récupérable, il peut souvent restaurer un fichier que d\'autres lecteurs refusent d\'ouvrir.',
      'Comment réparer un PDF',
      'Déposez votre PDF endommagé dans la zone de dépôt. L\'outil analyse la structure du fichier, identifie les erreurs ou corruptions, et tente de reconstruire un PDF valide à partir du contenu récupérable. Cliquez sur Réparer et téléchargez le fichier restauré. Les résultats dépendent du niveau de corruption.',
      'Quand réparer un PDF',
      'La réparation PDF est utile lorsqu\'un fichier ne s\'ouvre pas dans Adobe Acrobat ou d\'autres lecteurs, lorsqu\'un PDF téléchargé est tronqué ou incomplet, lorsqu\'un PDF sauvegardé sur une connexion instable est illisible, ou lorsqu\'un document stocké sur un disque endommagé affiche des erreurs à l\'ouverture.',
      'Pourquoi utiliser FusionPDF pour la réparation',
      'FusionPDF tente la réparation entièrement dans le navigateur via PDF.js et PDF-lib pour l\'analyse et la reconstruction — votre fichier ne quitte jamais votre appareil. L\'outil est gratuit, ne requiert aucun compte et fonctionne sans installation. Il corrige avec succès de nombreux patterns de corruption courants.',
    ),
  },

  'resize': {
    'en': blk(
      'Resize PDF Pages Free Online — Change Page Size to A4, Letter or Custom',
      'FusionPDF\'s PDF resizing tool lets you change the page dimensions of any PDF to a standard format like A4, A3, US Letter, or Legal — or set custom width and height values. All processing happens in your browser with no server upload, keeping your documents private and the operation instant.',
      'How to Resize PDF Pages',
      'Upload your PDF and select the target page size from the presets (A4, A3, Letter, Legal, A5) or enter custom dimensions in millimeters or inches. Choose whether to scale the content to fit the new page size or keep it at its original position. Click Resize and download your reformatted PDF.',
      'When to Resize a PDF',
      'Resizing is useful when you need to print a PDF on a different paper format than it was designed for, when a client requires a specific page size for a submission, when converting between US Letter and A4 formats for international distribution, or when preparing documents for binding with non-standard dimensions.',
      'Why Resize PDFs with FusionPDF',
      'FusionPDF resizes page dimensions locally in your browser using PDF-lib — no file is sent to a server. The tool scales or repositions content accurately for any target size. It is completely free, requires no account, and works on desktop and mobile. Custom dimensions give you full control over the output format.',
    ),
    'fr': blk(
      'Redimensionner un PDF en ligne gratuitement — Changer le format de page en A4, Letter ou personnalisé',
      'L\'outil de redimensionnement de FusionPDF vous permet de modifier les dimensions des pages d\'un PDF vers un format standard comme A4, A3, US Letter, Légal — ou de définir des dimensions personnalisées. Tout s\'effectue dans votre navigateur sans upload serveur, vos documents restent privés.',
      'Comment redimensionner les pages PDF',
      'Importez votre PDF et sélectionnez le format cible parmi les préréglages (A4, A3, Letter, Legal, A5) ou saisissez des dimensions personnalisées en millimètres ou pouces. Choisissez de redimensionner le contenu pour qu\'il s\'adapte au nouveau format ou de le conserver à sa position originale. Cliquez sur Redimensionner.',
      'Quand redimensionner un PDF',
      'Le redimensionnement est utile pour imprimer un PDF sur un format papier différent, lorsqu\'un client exige un format de page spécifique pour une soumission, pour convertir entre US Letter et A4 pour une distribution internationale, ou pour préparer des documents à relier avec des dimensions non standard.',
      'Pourquoi redimensionner avec FusionPDF',
      'FusionPDF redimensionne les dimensions de page localement via PDF-lib — aucun fichier n\'est envoyé sur un serveur. L\'outil redimensionne ou repositionne le contenu avec précision pour n\'importe quelle taille cible. Totalement gratuit, sans compte, fonctionne sur ordinateur et mobile. Les dimensions personnalisées offrent un contrôle total.',
    ),
  },

  'reverse': {
    'en': blk(
      'Reverse PDF Page Order Free Online — Flip Page Sequence Instantly',
      'FusionPDF\'s page reversal tool inverts the page order of any PDF with a single click — the last page becomes the first, the first becomes the last, and all pages in between are rearranged in reverse sequence. No server upload required; the operation runs entirely in your browser in seconds.',
      'How to Reverse PDF Page Order',
      'Drop your PDF into the upload area. Click Reverse Page Order. The tool reads the document, reverses the sequence of all pages using PDF-lib, and generates a new PDF with the inverted order. Download the reversed file immediately — no settings required, no preview needed unless you want to verify the result.',
      'When to Reverse a PDF',
      'Reversing page order is useful when your printer or scanner outputs pages in the wrong direction, when a document was assembled in reverse chronological order and needs to be flipped, when creating back-to-front reading formats, or when combining a reversed scan batch to reconstruct the correct page sequence using the interleave tool.',
      'Why Reverse PDFs with FusionPDF',
      'The entire reversal process runs in your browser — PDF-lib reorders the pages locally without re-encoding any content. Your file never reaches a server. FusionPDF is completely free, works without an account or installation, and handles PDFs of any length. The reversed PDF downloads in seconds.',
    ),
    'fr': blk(
      'Inverser l\'ordre des pages PDF en ligne gratuitement — Retourner la séquence en un clic',
      'L\'outil d\'inversion de FusionPDF renverse l\'ordre des pages de n\'importe quel PDF en un seul clic — la dernière page devient la première, la première devient la dernière, et toutes les pages intermédiaires sont réarrangées dans l\'ordre inverse. Aucun upload serveur ; tout s\'effectue dans votre navigateur.',
      'Comment inverser l\'ordre des pages PDF',
      'Déposez votre PDF dans la zone de dépôt. Cliquez sur Inverser l\'ordre des pages. L\'outil lit le document, inverse la séquence de toutes les pages via PDF-lib et génère un nouveau PDF avec l\'ordre inversé. Téléchargez le fichier inversé immédiatement — aucun réglage requis.',
      'Quand inverser un PDF',
      'L\'inversion de l\'ordre des pages est utile lorsque votre imprimante ou scanner produit les pages dans le mauvais sens, lorsqu\'un document assemblé en ordre chronologique inversé doit être retourné, pour créer des formats de lecture de droite à gauche, ou pour recombiner un lot de scans inversés avec l\'outil d\'interfoliation.',
      'Pourquoi inverser avec FusionPDF',
      'Tout le processus d\'inversion s\'effectue dans votre navigateur — PDF-lib réordonne les pages localement sans réencodage. Votre fichier n\'atteint jamais un serveur. FusionPDF est totalement gratuit, fonctionne sans compte ni installation et gère les PDF de toute longueur. Le PDF inversé se télécharge en quelques secondes.',
    ),
  },

  'thumbnails': {
    'en': blk(
      'Generate PDF Thumbnails Free Online — Preview Every Page as an Image',
      'FusionPDF\'s thumbnail generator converts every page of a PDF into a small preview image directly in your browser. Get a quick visual overview of the document content, download individual page previews, or export all thumbnails as a ZIP archive — without uploading your PDF to any server.',
      'How to Generate PDF Thumbnails',
      'Drop your PDF into the upload area. The tool renders each page using PDF.js and displays thumbnail previews in a grid. Choose the thumbnail size (small, medium, or large) and image format (JPG or PNG). Click Generate Thumbnails to download all previews as a ZIP file, or click individual thumbnails to download them separately.',
      'When PDF Thumbnails Are Useful',
      'Thumbnails are useful when you need a quick visual index of a multi-page document, when creating a document preview for a website or app, when preparing presentation slides showing a PDF overview, when checking page content without opening a full PDF viewer, or when selecting specific pages to share without revealing the whole document.',
      'Why Use FusionPDF for Thumbnails',
      'FusionPDF generates thumbnails entirely in your browser using PDF.js for rendering — your PDF never leaves your device. The tool is free, instant, and works without any account or installation. Thumbnails are generated at high quality and download individually or as a convenient ZIP archive.',
    ),
    'fr': blk(
      'Générer des miniatures PDF en ligne gratuitement — Aperçu de chaque page en image',
      'Le générateur de miniatures de FusionPDF convertit chaque page d\'un PDF en image de prévisualisation directement dans votre navigateur. Obtenez un aperçu visuel rapide du contenu du document, téléchargez des aperçus de pages individuelles ou exportez toutes les miniatures en archive ZIP — sans rien envoyer sur un serveur.',
      'Comment générer des miniatures PDF',
      'Déposez votre PDF dans la zone de dépôt. L\'outil rend chaque page via PDF.js et affiche les miniatures dans une grille. Choisissez la taille (petite, moyenne, grande) et le format image (JPG ou PNG). Cliquez sur Générer les miniatures pour télécharger toutes les prévisualisations en ZIP, ou cliquez sur une miniature individuelle.',
      'Quand les miniatures PDF sont utiles',
      'Les miniatures sont utiles pour un index visuel rapide d\'un document multi-pages, pour créer un aperçu de document sur un site web ou une application, pour préparer des diapositives montrant un aperçu PDF, pour vérifier le contenu des pages sans ouvrir un lecteur complet, ou pour sélectionner des pages à partager sans révéler tout le document.',
      'Pourquoi utiliser FusionPDF pour les miniatures',
      'FusionPDF génère les miniatures entièrement dans votre navigateur via PDF.js — votre PDF ne quitte jamais votre appareil. L\'outil est gratuit, instantané et fonctionne sans compte ni installation. Les miniatures sont générées en haute qualité et se téléchargent individuellement ou en archive ZIP pratique.',
    ),
  },

  'booklet': {
    'en': blk(
      'Create PDF Booklet Free Online — Impose Pages for Folded Printing',
      'FusionPDF\'s booklet tool rearranges PDF pages into booklet (saddle-stitch) imposition order — so when you print double-sided and fold the sheets, the pages appear in the correct reading sequence. Ideal for creating folded brochures, programs, zines, and small booklets from any PDF.',
      'How to Create a PDF Booklet',
      'Upload your PDF. The tool automatically calculates the booklet imposition layout — rearranging pages so that printing them double-sided and folding the stack in half produces a correctly ordered booklet. Choose A4 or Letter output sheet size. Click Create Booklet and download the imposed PDF ready to print.',
      'When to Create a Booklet Layout',
      'Booklet imposition is useful when printing event programs, small catalogues, instruction manuals, folded handouts, zines, or any document meant to be read in a folded format. It eliminates the need for professional desktop publishing software to achieve correct page imposition for home or office printing.',
      'Why Use FusionPDF for Booklet Creation',
      'FusionPDF calculates and applies booklet imposition entirely in your browser with no server upload. PDF-lib rearranges page content accurately for any document length, automatically padding with blank pages if needed to complete the booklet. The tool is free, works on any device, and requires no account.',
    ),
    'fr': blk(
      'Créer un livret PDF en ligne gratuitement — Imposer les pages pour l\'impression pliée',
      'L\'outil livret de FusionPDF réorganise les pages PDF en ordre d\'imposition livret (cahier), de sorte qu\'en imprimant recto-verso et en pliant les feuilles, les pages apparaissent dans la bonne séquence de lecture. Idéal pour créer des brochures pliées, programmes, zines et petits livrets depuis n\'importe quel PDF.',
      'Comment créer un livret PDF',
      'Importez votre PDF. L\'outil calcule automatiquement la mise en page d\'imposition livret — réorganisant les pages de sorte qu\'en les imprimant recto-verso et en pliant la pile en deux, on obtient un livret correctement ordonné. Choisissez le format de sortie A4 ou Letter. Cliquez sur Créer le livret.',
      'Quand créer un livret',
      'L\'imposition livret est utile pour imprimer des programmes d\'événements, petits catalogues, manuels d\'instructions, supports pliés, zines ou tout document destiné à être lu en format plié. Elle élimine le besoin de logiciels PAO professionnels pour obtenir une imposition correcte pour l\'impression domestique ou bureau.',
      'Pourquoi utiliser FusionPDF pour les livrets',
      'FusionPDF calcule et applique l\'imposition livret entièrement dans votre navigateur sans upload serveur. PDF-lib réorganise le contenu des pages avec précision pour n\'importe quelle longueur de document, ajoutant automatiquement des pages blanches si nécessaire. L\'outil est gratuit, fonctionne sur tous les appareils.',
    ),
  },

  'excel-to-pdf': {
    'en': blk(
      'Excel to PDF Converter Free Online — Convert XLSX to PDF in Your Browser',
      'FusionPDF\'s Excel to PDF converter transforms XLSX and XLS spreadsheets into PDF documents directly in your browser — no Microsoft Office or Google Sheets required. Tables, formulas, cell values, and basic formatting are preserved in the output PDF, ready to share or archive.',
      'How to Convert Excel to PDF',
      'Drop your XLSX or XLS file into the upload area. The tool reads the spreadsheet using SheetJS and renders each sheet as a formatted PDF page. Choose which sheets to include and click Convert. Your PDF downloads immediately — all cell values and table structure are preserved in a clean, printable layout.',
      'When to Convert Excel to PDF',
      'Converting Excel files to PDF is useful when sharing financial reports with stakeholders who don\'t have Excel, submitting spreadsheets to clients or authorities in a non-editable format, archiving data tables for long-term storage, or distributing price lists, schedules, or inventory tables as read-only documents.',
      'Why Convert Excel to PDF with FusionPDF',
      'FusionPDF converts Excel files entirely in your browser using SheetJS — your spreadsheet data never reaches a server. The tool is free, requires no account or Microsoft Office license, and works on any device. Conversion takes seconds regardless of the number of rows or sheets in your file.',
    ),
    'fr': blk(
      'Convertir Excel en PDF en ligne gratuitement — Transformer XLSX en PDF dans votre navigateur',
      'Le convertisseur Excel vers PDF de FusionPDF transforme les fichiers XLSX et XLS en documents PDF directement dans votre navigateur — sans Microsoft Office ni Google Sheets. Les tableaux, valeurs de cellules et la mise en forme de base sont préservés dans le PDF de sortie, prêt à partager ou archiver.',
      'Comment convertir Excel en PDF',
      'Déposez votre fichier XLSX ou XLS dans la zone de dépôt. L\'outil lit le classeur via SheetJS et rend chaque feuille comme une page PDF formatée. Choisissez les feuilles à inclure et cliquez sur Convertir. Votre PDF se télécharge immédiatement avec toutes les valeurs de cellules et la structure du tableau préservées.',
      'Quand convertir Excel en PDF',
      'La conversion Excel vers PDF est utile pour partager des rapports financiers avec des parties prenantes sans Excel, soumettre des classeurs à des clients ou autorités dans un format non modifiable, archiver des tableaux de données, ou distribuer des listes de prix, plannings ou inventaires en lecture seule.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit les fichiers Excel entièrement dans votre navigateur via SheetJS — vos données de classeur n\'atteignent jamais un serveur. L\'outil est gratuit, ne requiert aucun compte ni licence Microsoft Office, et fonctionne sur tous les appareils. La conversion prend quelques secondes quelle que soit la taille du fichier.',
    ),
  },

  'grayscale': {
    'en': blk(
      'Convert PDF to Grayscale Free Online — Remove Color from Any PDF',
      'FusionPDF\'s grayscale tool converts any color PDF to black and white directly in your browser. All color images, colored text, and colored backgrounds are desaturated to shades of gray — reducing file size and making the document print-ready for monochrome printers, all without uploading your file.',
      'How to Convert a PDF to Grayscale',
      'Drop your PDF into the upload area. The tool processes every page, converting all color content to grayscale using a luminance-preserving algorithm that maintains readability and visual contrast. Click Convert to Grayscale and download the black-and-white PDF immediately. The file size is typically reduced compared to the color original.',
      'When to Convert a PDF to Grayscale',
      'Grayscale conversion is useful when printing on a monochrome printer to avoid color printing costs, when submitting documents to platforms that require black-and-white files, when preparing scanned documents for OCR processing, or when reducing file size by removing color image data from a document.',
      'Why Convert to Grayscale with FusionPDF',
      'FusionPDF converts color to grayscale entirely in your browser — your PDF never reaches a server. The tool uses PDF.js and canvas-based processing to desaturate each page accurately. It is free, requires no account, and works on any device. The resulting PDF is smaller and print-ready for any monochrome output device.',
    ),
    'fr': blk(
      'Convertir un PDF en niveaux de gris en ligne gratuitement — Supprimer les couleurs d\'un PDF',
      'L\'outil de conversion en niveaux de gris de FusionPDF transforme n\'importe quel PDF couleur en noir et blanc directement dans votre navigateur. Toutes les images colorées, textes colorés et arrière-plans sont désaturés en nuances de gris — réduisant la taille du fichier et préparant le document pour impression monochrome.',
      'Comment convertir un PDF en niveaux de gris',
      'Déposez votre PDF dans la zone de dépôt. L\'outil traite chaque page, convertissant tout le contenu couleur en niveaux de gris via un algorithme préservant la luminance et le contraste visuel. Cliquez sur Convertir en niveaux de gris et téléchargez le PDF noir et blanc immédiatement.',
      'Quand convertir un PDF en niveaux de gris',
      'La conversion en niveaux de gris est utile pour imprimer sur une imprimante monochrome sans frais d\'impression couleur, pour soumettre des documents à des plateformes exigeant des fichiers en noir et blanc, pour préparer des documents scannés pour la reconnaissance OCR, ou pour réduire la taille du fichier.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit en niveaux de gris entièrement dans votre navigateur — votre PDF n\'atteint jamais un serveur. L\'outil utilise PDF.js et un traitement par canvas pour désaturer chaque page avec précision. Gratuit, sans compte, fonctionne sur tous les appareils. Le PDF résultant est plus léger et prêt pour toute imprimante monochrome.',
    ),
  },

  'html-to-pdf': {
    'en': blk(
      'HTML to PDF Converter Free Online — Convert Webpages and HTML Files to PDF',
      'FusionPDF\'s HTML to PDF converter transforms HTML files or raw HTML code into a PDF document directly in your browser. Paste HTML markup or upload an HTML file, and the tool renders it as a clean PDF page — ideal for archiving web content, generating reports from HTML templates, or converting email templates.',
      'How to Convert HTML to PDF',
      'Paste your HTML code into the editor or upload an .html file. The tool renders the HTML using the browser\'s native engine and converts the output to PDF using jsPDF. Choose page size (A4 or Letter) and orientation. Click Convert and download your PDF — inline styles and basic CSS are supported.',
      'When to Convert HTML to PDF',
      'HTML to PDF conversion is useful when archiving a webpage or web application output as a static document, when generating client-facing PDF reports from HTML templates, when converting email newsletter designs to PDF format for review, or when saving web-based invoices, receipts, or confirmations as permanent records.',
      'Why Convert HTML to PDF with FusionPDF',
      'FusionPDF converts HTML to PDF entirely in your browser — no HTML content is sent to a server. jsPDF renders the output locally, keeping your data private. The tool is free, requires no account, and works without installation. It supports standard HTML markup and inline CSS for common formatting needs.',
    ),
    'fr': blk(
      'Convertir HTML en PDF en ligne gratuitement — Transformer des pages web et fichiers HTML en PDF',
      'Le convertisseur HTML vers PDF de FusionPDF transforme des fichiers HTML ou du code HTML brut en document PDF directement dans votre navigateur. Collez du balisage HTML ou importez un fichier HTML, et l\'outil le rend comme une page PDF propre — idéal pour archiver du contenu web ou générer des rapports depuis des modèles HTML.',
      'Comment convertir HTML en PDF',
      'Collez votre code HTML dans l\'éditeur ou importez un fichier .html. L\'outil rend le HTML via le moteur natif du navigateur et convertit la sortie en PDF avec jsPDF. Choisissez le format (A4 ou Letter) et l\'orientation. Cliquez sur Convertir et téléchargez votre PDF — les styles inline et le CSS de base sont pris en charge.',
      'Quand convertir HTML en PDF',
      'La conversion HTML vers PDF est utile pour archiver une page web en document statique, générer des rapports PDF clients depuis des modèles HTML, convertir des designs de newsletters en PDF pour révision, ou sauvegarder des factures, reçus ou confirmations web en documents permanents.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit HTML en PDF entièrement dans votre navigateur — aucun contenu HTML n\'est envoyé à un serveur. jsPDF rend la sortie localement, gardant vos données privées. L\'outil est gratuit, ne requiert aucun compte et fonctionne sans installation. Il prend en charge le balisage HTML standard et le CSS inline.',
    ),
  },

  'img-to-pdf': {
    'en': blk(
      'Image to PDF Converter Free Online — Convert JPG, PNG and More to PDF',
      'FusionPDF\'s image to PDF converter transforms JPG, PNG, WebP, GIF, and BMP images into a single PDF document directly in your browser. Add multiple images, reorder them, and combine them into a multi-page PDF in seconds — with no upload to any server and no account required.',
      'How to Convert Images to PDF',
      'Drop one or more image files into the upload area. Drag the thumbnails to set the order of pages in the final PDF. Choose page size (A4, Letter, or fit to image) and whether to add margins. Click Convert to PDF and download your multi-page document instantly — each image becomes one page.',
      'When to Convert Images to PDF',
      'Image to PDF conversion is useful when scanning physical documents page by page with a smartphone camera, when submitting photo-based documents in a single file format, when archiving a series of screenshots as a document, or when combining photos and graphics into a portfolio or presentation.',
      'Why Convert Images to PDF with FusionPDF',
      'FusionPDF converts images to PDF entirely in your browser using PDF-lib — your image files never leave your device. The tool is free, supports batch conversion of multiple images in one go, and works on any device. No account or software installation is required to get a professional multi-page PDF in seconds.',
    ),
    'fr': blk(
      'Convertir des images en PDF en ligne gratuitement — JPG, PNG et autres vers PDF',
      'Le convertisseur image vers PDF de FusionPDF transforme des images JPG, PNG, WebP, GIF et BMP en un seul document PDF directement dans votre navigateur. Ajoutez plusieurs images, réorganisez-les et combinez-les en un PDF multi-pages en quelques secondes — sans aucun upload ni compte requis.',
      'Comment convertir des images en PDF',
      'Déposez un ou plusieurs fichiers image dans la zone de dépôt. Glissez les miniatures pour définir l\'ordre des pages dans le PDF final. Choisissez le format (A4, Letter ou ajusté à l\'image) et les marges. Cliquez sur Convertir en PDF et téléchargez votre document multi-pages — chaque image devient une page.',
      'Quand convertir des images en PDF',
      'La conversion image vers PDF est utile pour numériser des documents physiques page par page avec un smartphone, soumettre des documents photographiques dans un format de fichier unique, archiver une série de captures d\'écran en document, ou combiner photos et graphiques dans un portfolio ou une présentation.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit les images en PDF entièrement dans votre navigateur via PDF-lib — vos fichiers image ne quittent jamais votre appareil. L\'outil est gratuit, prend en charge la conversion par lot de plusieurs images, et fonctionne sur tous les appareils. Aucun compte ni installation requis.',
    ),
  },

  'insert-blank': {
    'en': blk(
      'Insert Blank Pages into PDF Free Online — Add Empty Pages at Any Position',
      'FusionPDF\'s blank page insertion tool lets you add one or more empty pages anywhere in a PDF — at the beginning, the end, or between specific existing pages. All processing happens in your browser with no server upload, and the blank pages are inserted instantly.',
      'How to Insert Blank Pages into a PDF',
      'Upload your PDF and specify where to insert blank pages: before page 1, after the last page, or after a specific page number. Set the number of blank pages to insert and their size (matching the document or a custom size). Click Insert and download the updated PDF with the empty pages included.',
      'When to Insert Blank Pages',
      'Inserting blank pages is useful when preparing a document for double-sided printing where facing pages must be blank, when adding spacer pages between chapters or sections, when creating a document structure with reserved pages for future content, or when adjusting page count for binding purposes.',
      'Why Insert Blank Pages with FusionPDF',
      'FusionPDF inserts blank pages locally in your browser using PDF-lib — your file is never uploaded to a server. The operation is instant, free, and works on any device without an account. Inserted blank pages match the document\'s existing page dimensions by default, keeping the layout consistent.',
    ),
    'fr': blk(
      'Insérer des pages blanches dans un PDF en ligne gratuitement — Ajouter des pages vides',
      'L\'outil d\'insertion de pages blanches de FusionPDF vous permet d\'ajouter une ou plusieurs pages vides n\'importe où dans un PDF — au début, à la fin ou entre des pages existantes spécifiques. Tout s\'effectue dans votre navigateur sans upload serveur, et les pages blanches sont insérées instantanément.',
      'Comment insérer des pages blanches dans un PDF',
      'Importez votre PDF et indiquez où insérer les pages blanches : avant la page 1, après la dernière page, ou après un numéro de page spécifique. Définissez le nombre de pages blanches à insérer et leur taille. Cliquez sur Insérer et téléchargez le PDF mis à jour avec les pages vides incluses.',
      'Quand insérer des pages blanches',
      'L\'insertion de pages blanches est utile pour préparer un document à l\'impression recto-verso où les pages en regard doivent être vides, pour ajouter des pages de séparation entre chapitres, pour créer une structure de document avec des pages réservées pour du contenu futur, ou pour ajuster le nombre de pages pour la reliure.',
      'Pourquoi insérer des pages blanches avec FusionPDF',
      'FusionPDF insère les pages blanches localement via PDF-lib — votre fichier n\'est jamais envoyé sur un serveur. L\'opération est instantanée, gratuite et fonctionne sur tous les appareils sans compte. Les pages blanches insérées correspondent par défaut aux dimensions des pages existantes du document.',
    ),
  },

  'n-up': {
    'en': blk(
      'N-Up PDF Free Online — Print Multiple Pages Per Sheet',
      'FusionPDF\'s N-Up tool rearranges PDF pages so that multiple pages appear on each printed sheet — 2-up (2 pages per sheet), 4-up (4 per sheet), or 6-up (6 per sheet). This reduces paper usage when printing large documents and is ideal for handouts, study notes, and draft reviews.',
      'How to Create an N-Up PDF',
      'Upload your PDF and choose the N-Up layout: 2, 4, or 6 pages per sheet. Select the output paper size (A4 or Letter) and the reading order of pages on each sheet (left-to-right or top-to-bottom). Click Create N-Up PDF and download the rearranged document ready for printing at the specified layout.',
      'When to Use N-Up Printing',
      'N-Up is useful when printing presentation slides as handouts (4 or 6 slides per page), when drafting large documents for review and wanting to save paper, when creating compact study sheets from lecture PDFs, or when printing tickets, coupons, or labels multiple-per-page for cutting.',
      'Why Use FusionPDF for N-Up Layouts',
      'FusionPDF applies N-Up imposition entirely in your browser using PDF-lib — your document never leaves your device. The tool is free, works without an account or installation, and handles documents of any length. The output PDF is ready to print immediately with the correct multi-page-per-sheet layout.',
    ),
    'fr': blk(
      'PDF N-Up en ligne gratuitement — Imprimer plusieurs pages par feuille',
      'L\'outil N-Up de FusionPDF réorganise les pages PDF pour que plusieurs pages apparaissent sur chaque feuille imprimée — 2-up (2 pages par feuille), 4-up (4 par feuille) ou 6-up (6 par feuille). Cela réduit la consommation de papier lors de l\'impression de grands documents et est idéal pour les supports de cours et brouillons.',
      'Comment créer un PDF N-Up',
      'Importez votre PDF et choisissez la mise en page N-Up : 2, 4 ou 6 pages par feuille. Sélectionnez le format papier de sortie (A4 ou Letter) et l\'ordre de lecture des pages sur chaque feuille. Cliquez sur Créer le PDF N-Up et téléchargez le document réorganisé prêt à imprimer.',
      'Quand utiliser l\'impression N-Up',
      'Le N-Up est utile pour imprimer des diapositives de présentation comme supports (4 ou 6 par page), pour imprimer de grands documents en brouillon en économisant du papier, pour créer des fiches de révision compactes depuis des PDF de cours, ou pour imprimer des tickets ou coupons en plusieurs exemplaires par page.',
      'Pourquoi utiliser FusionPDF pour le N-Up',
      'FusionPDF applique l\'imposition N-Up entièrement dans votre navigateur via PDF-lib — votre document ne quitte jamais votre appareil. L\'outil est gratuit, fonctionne sans compte ni installation et gère les documents de toute longueur. Le PDF de sortie est immédiatement prêt à imprimer avec la mise en page correcte.',
    ),
  },

  'ocr': {
    'en': blk(
      'PDF OCR Free Online — Extract Text from Scanned PDFs and Images',
      'FusionPDF\'s OCR tool uses Tesseract.js to recognize and extract text from scanned PDFs, image-based documents, and photographed pages — directly in your browser. Convert a scanned PDF into a searchable, copy-paste-ready text file without uploading anything to a server.',
      'How to Run OCR on a PDF',
      'Drop your scanned PDF or image-based PDF into the upload area. Select the document language to improve recognition accuracy. The tool renders each page using PDF.js and runs Tesseract.js OCR on every page. Click Run OCR and download a .txt file with the recognized text from every page in reading order.',
      'When to Use PDF OCR',
      'OCR is essential when working with scanned books or archives, photographed receipts or invoices, faxed documents saved as PDF images, legacy contracts stored as image-only PDFs, or any PDF where you cannot select or copy text because it has no embedded text layer.',
      'Why Use FusionPDF for OCR',
      'FusionPDF runs OCR entirely in your browser using Tesseract.js — your scanned documents never leave your device and are never processed on a server. The tool is free, supports multiple languages including English, French, German, Spanish, and more, and requires no account or software installation.',
    ),
    'fr': blk(
      'OCR PDF en ligne gratuitement — Extraire le texte des PDF scannés et images',
      'L\'outil OCR de FusionPDF utilise Tesseract.js pour reconnaître et extraire le texte des PDF scannés, documents basés sur des images et pages photographiées — directement dans votre navigateur. Convertissez un PDF scanné en fichier texte consultable et copiable sans rien envoyer sur un serveur.',
      'Comment lancer l\'OCR sur un PDF',
      'Déposez votre PDF scanné ou basé sur des images dans la zone de dépôt. Sélectionnez la langue du document pour améliorer la précision de reconnaissance. L\'outil rend chaque page via PDF.js et exécute Tesseract.js OCR sur chaque page. Cliquez sur Lancer l\'OCR et téléchargez un fichier .txt avec le texte reconnu.',
      'Quand utiliser l\'OCR PDF',
      'L\'OCR est indispensable pour travailler avec des livres ou archives numérisés, des reçus ou factures photographiés, des fax sauvegardés en PDF image, des contrats anciens stockés en PDF image seule, ou tout PDF où vous ne pouvez pas sélectionner ou copier le texte car il n\'a pas de couche texte intégrée.',
      'Pourquoi utiliser FusionPDF pour l\'OCR',
      'FusionPDF exécute l\'OCR entièrement dans votre navigateur via Tesseract.js — vos documents scannés ne quittent jamais votre appareil et ne sont jamais traités sur un serveur. L\'outil est gratuit, prend en charge plusieurs langues (français, anglais, allemand, espagnol, etc.) et ne requiert aucun compte.',
    ),
  },

  'page-numbers': {
    'en': blk(
      'Add Page Numbers to PDF Free Online — Stamp Pages Automatically',
      'FusionPDF\'s page number tool automatically stamps page numbers on every page of a PDF, directly in your browser. Choose the position (header or footer, left, center, or right), font size, numbering style, and starting number — then download your paginated PDF instantly with no server upload.',
      'How to Add Page Numbers to a PDF',
      'Upload your PDF and configure the numbering options: choose the position on the page, select a font size, choose the format (1, Page 1, 1 of N, etc.), and set the starting page number. You can also skip the first page if the document has a cover. Click Add Page Numbers and download the stamped PDF.',
      'When to Add Page Numbers to a PDF',
      'Page numbers are essential for multi-page professional documents: reports, contracts, legal briefs, academic papers, technical manuals, and presentation handouts. They help readers navigate, allow accurate references ("see page 12"), and are often required by academic institutions or legal systems for submitted documents.',
      'Why Add Page Numbers with FusionPDF',
      'FusionPDF stamps page numbers entirely in your browser using PDF-lib — your document never reaches a server. The tool is free, offers flexible positioning and format options, and works on any device without an account. Page numbers are rendered as clean vector text directly into the PDF structure.',
    ),
    'fr': blk(
      'Ajouter des numéros de page à un PDF en ligne gratuitement — Paginer automatiquement',
      'L\'outil de numérotation de FusionPDF tamponn automatiquement des numéros de page sur chaque page d\'un PDF, directement dans votre navigateur. Choisissez la position (en-tête ou pied de page, gauche, centre ou droite), la taille de police, le style de numérotation et le numéro de départ — téléchargez votre PDF paginé instantanément.',
      'Comment ajouter des numéros de page à un PDF',
      'Importez votre PDF et configurez les options de numérotation : choisissez la position sur la page, la taille de police, le format (1, Page 1, 1 sur N, etc.) et le numéro de page de départ. Vous pouvez aussi ignorer la première page si le document a une couverture. Cliquez sur Ajouter les numéros de page.',
      'Quand ajouter des numéros de page',
      'Les numéros de page sont essentiels pour les documents professionnels multi-pages : rapports, contrats, mémoires juridiques, travaux académiques, manuels techniques et supports de présentation. Ils aident les lecteurs à naviguer, permettent des références précises et sont souvent exigés par les institutions académiques ou les systèmes juridiques.',
      'Pourquoi ajouter des numéros de page avec FusionPDF',
      'FusionPDF tampon les numéros de page entièrement dans votre navigateur via PDF-lib — votre document n\'atteint jamais un serveur. L\'outil est gratuit, offre des options flexibles de positionnement et de format, et fonctionne sur tous les appareils sans compte. Les numéros de page sont rendus comme texte vectoriel propre.',
    ),
  },

  'pdf-to-img': {
    'en': blk(
      'PDF to Image Converter Free Online — Convert PDF Pages to JPG or PNG',
      'FusionPDF\'s PDF to image converter renders every page of a PDF as a high-quality JPG or PNG image, directly in your browser. Download individual page images or export all pages as a ZIP archive — no server upload, no account, and no quality loss from re-encoding.',
      'How to Convert PDF to Images',
      'Drop your PDF into the upload area. The tool renders each page using PDF.js at the resolution you choose (72, 150, or 300 DPI). Select JPG for smaller files or PNG for lossless quality. Click Convert to Images and download individual images or all pages packaged in a ZIP file ready to use.',
      'When to Convert a PDF to Images',
      'PDF to image conversion is useful when you need to embed PDF content into a web page that doesn\'t support PDF display, when inserting PDF pages into a presentation or Word document, when extracting specific pages as images for use in design tools, or when archiving document pages in a universal image format.',
      'Why Convert PDF to Images with FusionPDF',
      'FusionPDF converts PDF pages to images entirely in your browser using PDF.js for rendering — your file never leaves your device. The tool supports multiple output resolutions, is completely free, requires no account, and works on any device. Results download individually or as a convenient ZIP archive.',
    ),
    'fr': blk(
      'Convertir un PDF en image en ligne gratuitement — PDF vers JPG ou PNG',
      'Le convertisseur PDF vers image de FusionPDF rend chaque page d\'un PDF en image JPG ou PNG haute qualité, directement dans votre navigateur. Téléchargez des images de pages individuelles ou exportez toutes les pages en archive ZIP — sans upload serveur, sans compte, sans perte de qualité.',
      'Comment convertir un PDF en images',
      'Déposez votre PDF dans la zone de dépôt. L\'outil rend chaque page via PDF.js à la résolution choisie (72, 150 ou 300 DPI). Sélectionnez JPG pour des fichiers plus légers ou PNG pour une qualité sans perte. Cliquez sur Convertir en images et téléchargez les images individuelles ou toutes les pages en ZIP.',
      'Quand convertir un PDF en images',
      'La conversion PDF vers images est utile pour intégrer du contenu PDF dans une page web ne supportant pas l\'affichage PDF, pour insérer des pages PDF dans une présentation ou document Word, pour extraire des pages spécifiques comme images pour des outils de design, ou pour archiver des pages de documents en format image universel.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit les pages PDF en images entièrement dans votre navigateur via PDF.js — votre fichier ne quitte jamais votre appareil. L\'outil prend en charge plusieurs résolutions de sortie, est totalement gratuit, ne requiert aucun compte et fonctionne sur tous les appareils. Téléchargement individuel ou en ZIP.',
    ),
  },

  'pdfa': {
    'en': blk(
      'Convert PDF to PDF/A Free Online — Archive-Compliant PDF Conversion',
      'FusionPDF\'s PDF/A converter transforms standard PDFs into PDF/A format — the ISO-standardized archiving format designed for long-term preservation. PDF/A ensures all fonts, colors, and content are self-contained in the file, making it readable decades from now without depending on external resources.',
      'How to Convert PDF to PDF/A',
      'Drop your PDF into the upload area. The tool analyzes the document and converts it to PDF/A-1b or PDF/A-2b format by embedding fonts, removing external dependencies, and ensuring color spaces meet the PDF/A specification. Click Convert to PDF/A and download the archive-ready document.',
      'When to Convert to PDF/A',
      'PDF/A is required for long-term digital archiving in government, legal, medical, and corporate contexts. It\'s the standard format for court submissions, medical record archiving, official administrative documents, and any file that must remain readable and verifiable for years or decades without depending on software availability.',
      'Why Convert to PDF/A with FusionPDF',
      'FusionPDF performs PDF/A conversion in your browser — your document never leaves your device. The tool is free, requires no account, and produces compliant output for common archiving needs. While highly complex PDFs with advanced features may require professional tools, FusionPDF handles the vast majority of standard documents accurately.',
    ),
    'fr': blk(
      'Convertir un PDF en PDF/A en ligne gratuitement — Conversion pour archivage à long terme',
      'Le convertisseur PDF/A de FusionPDF transforme les PDF standard en format PDF/A — le format d\'archivage normalisé ISO conçu pour la préservation à long terme. Le PDF/A garantit que polices, couleurs et contenu sont auto-contenus dans le fichier, le rendant lisible des décennies plus tard.',
      'Comment convertir un PDF en PDF/A',
      'Déposez votre PDF dans la zone de dépôt. L\'outil analyse le document et le convertit en format PDF/A-1b ou PDF/A-2b en intégrant les polices, supprimant les dépendances externes et s\'assurant que les espaces colorimétriques respectent la spécification PDF/A. Cliquez sur Convertir en PDF/A.',
      'Quand convertir en PDF/A',
      'Le PDF/A est requis pour l\'archivage numérique à long terme dans les contextes gouvernementaux, juridiques, médicaux et d\'entreprise. C\'est le format standard pour les soumissions judiciaires, l\'archivage de dossiers médicaux, les documents administratifs officiels et tout fichier devant rester lisible et vérifiable pendant des années.',
      'Pourquoi convertir en PDF/A avec FusionPDF',
      'FusionPDF effectue la conversion PDF/A dans votre navigateur — votre document ne quitte jamais votre appareil. L\'outil est gratuit, ne requiert aucun compte et produit une sortie conforme pour les besoins d\'archivage courants. Il gère avec précision la grande majorité des documents standards.',
    ),
  },

  'protect': {
    'en': blk(
      'Password Protect PDF Free Online — Encrypt PDF with a Password',
      'FusionPDF\'s PDF protection tool lets you add a password to any PDF directly in your browser. Set an open password to restrict who can view the document, or set permissions passwords to control printing, copying, and editing rights. All encryption happens locally — your file never reaches a server.',
      'How to Password Protect a PDF',
      'Drop your PDF into the upload area. Enter the password you want to set — either a user password (required to open the file) or an owner password (controls editing and printing permissions). Choose the encryption level (128-bit RC4 or 256-bit AES). Click Protect and download your encrypted PDF immediately.',
      'When to Password Protect a PDF',
      'Password protection is useful when sharing confidential documents via email or cloud storage, when distributing proprietary content that should not be freely copied or printed, when sending sensitive personal data that requires access control, or when complying with policies that require document-level access restrictions.',
      'Why Protect PDFs with FusionPDF',
      'FusionPDF encrypts PDFs locally in your browser using PDF-lib — the password and the document content never leave your device. The tool is free, requires no account, and supports both user and owner passwords with AES-256 encryption. Your protected PDF downloads immediately after encryption.',
    ),
    'fr': blk(
      'Protéger un PDF par mot de passe en ligne gratuitement — Chiffrer un PDF',
      'L\'outil de protection de FusionPDF vous permet d\'ajouter un mot de passe à n\'importe quel PDF directement dans votre navigateur. Définissez un mot de passe d\'ouverture pour restreindre l\'accès, ou un mot de passe de permissions pour contrôler l\'impression, la copie et les droits de modification. Tout le chiffrement s\'effectue localement.',
      'Comment protéger un PDF par mot de passe',
      'Déposez votre PDF dans la zone de dépôt. Saisissez le mot de passe à définir — soit un mot de passe utilisateur (requis pour ouvrir le fichier) soit un mot de passe propriétaire (contrôle les droits de modification et d\'impression). Choisissez le niveau de chiffrement (RC4 128 bits ou AES 256 bits). Cliquez sur Protéger.',
      'Quand protéger un PDF par mot de passe',
      'La protection par mot de passe est utile pour partager des documents confidentiels par e-mail ou stockage cloud, pour distribuer du contenu propriétaire qui ne doit pas être librement copié, pour envoyer des données personnelles sensibles nécessitant un contrôle d\'accès, ou pour respecter des politiques exigeant des restrictions d\'accès au niveau du document.',
      'Pourquoi protéger avec FusionPDF',
      'FusionPDF chiffre les PDF localement dans votre navigateur via PDF-lib — le mot de passe et le contenu du document ne quittent jamais votre appareil. L\'outil est gratuit, ne requiert aucun compte et prend en charge les mots de passe utilisateur et propriétaire avec chiffrement AES-256.',
    ),
  },

  'scan-to-pdf': {
    'en': blk(
      'Scan to PDF Free Online — Convert Camera Photos to a PDF Document',
      'FusionPDF\'s scan-to-PDF tool converts photos taken with your smartphone or camera into a clean, multi-page PDF document directly in your browser. Capture documents, receipts, contracts, or whiteboards and combine them into a single PDF — without any cloud upload or mobile app.',
      'How to Scan to PDF',
      'Click to access your device\'s camera or upload photos already taken. The tool applies auto-enhancement — straightening, contrast adjustment, and perspective correction — to make the scanned content clear and readable. Arrange the pages in order, then click Create PDF to download a clean multi-page document.',
      'When to Use Scan to PDF',
      'Scan to PDF is useful when digitizing physical documents without a flatbed scanner, when capturing handwritten notes or whiteboards after a meeting, when photographing receipts for expense reports, when scanning signed contracts for archiving, or when converting any paper document to a shareable digital format on the go.',
      'Why Scan to PDF with FusionPDF',
      'FusionPDF processes your camera photos locally in the browser — your images are never uploaded to a server. The tool is free, works on any smartphone with a browser, and requires no app download or account. The result is a clean multi-page PDF ready to share by email or store in the cloud.',
    ),
    'fr': blk(
      'Scanner vers PDF en ligne gratuitement — Convertir des photos en document PDF',
      'L\'outil Scan vers PDF de FusionPDF convertit des photos prises avec votre smartphone ou appareil photo en document PDF multi-pages propre, directement dans votre navigateur. Capturez des documents, reçus, contrats ou tableaux blancs et combinez-les en un seul PDF — sans upload cloud ni application mobile.',
      'Comment scanner vers PDF',
      'Cliquez pour accéder à la caméra de votre appareil ou importez des photos déjà prises. L\'outil applique une amélioration automatique — redressement, ajustement du contraste, correction de perspective — pour rendre le contenu scanné clair et lisible. Arrangez les pages et cliquez sur Créer le PDF.',
      'Quand utiliser Scan vers PDF',
      'Scan vers PDF est utile pour numériser des documents physiques sans scanner à plat, capturer des notes manuscrites ou tableaux blancs après une réunion, photographier des reçus pour des notes de frais, scanner des contrats signés pour archivage, ou convertir tout document papier en format numérique partageable.',
      'Pourquoi scanner avec FusionPDF',
      'FusionPDF traite vos photos localement dans le navigateur — vos images ne sont jamais envoyées sur un serveur. L\'outil est gratuit, fonctionne sur tout smartphone avec navigateur, et ne nécessite aucun téléchargement d\'application ni compte. Le résultat est un PDF multi-pages propre prêt à partager.',
    ),
  },

  'sign': {
    'en': blk(
      'Sign PDF Free Online — Add Your Signature Without Printing',
      'FusionPDF\'s PDF signing tool lets you add a handwritten or typed signature to any PDF directly in your browser. Draw your signature with a mouse or touchscreen, type it in a signature font, or upload an image of your signature. Place it anywhere on any page and download the signed PDF instantly.',
      'How to Sign a PDF Online',
      'Upload your PDF and click the page where you want to place your signature. Choose your signature type: draw it freehand, type your name in a cursive font, or upload an image. Resize and reposition the signature as needed. Click Apply Signature and download the signed PDF — no printing or scanning required.',
      'When to Sign a PDF Online',
      'Online PDF signing is useful for signing contracts, agreements, authorization forms, consent documents, and any paperwork that requires a personal signature. It eliminates the print-sign-scan workflow, saving time when handling routine document approvals, especially for remote or home office situations.',
      'Why Sign PDFs with FusionPDF',
      'FusionPDF adds signatures entirely in your browser — your document and signature data never leave your device. The tool is free, requires no account, and works on desktop and mobile including touchscreen devices. Signatures are embedded directly into the PDF page content for maximum compatibility.',
    ),
    'fr': blk(
      'Signer un PDF en ligne gratuitement — Apposer votre signature sans imprimer',
      'L\'outil de signature de FusionPDF vous permet d\'ajouter une signature manuscrite ou tapée à n\'importe quel PDF directement dans votre navigateur. Dessinez votre signature à la souris ou sur écran tactile, tapez-la dans une police signature, ou importez une image de votre signature. Placez-la n\'importe où.',
      'Comment signer un PDF en ligne',
      'Importez votre PDF et cliquez sur la page où vous souhaitez placer votre signature. Choisissez le type de signature : dessinée à main levée, tapée en police cursive, ou importée en image. Redimensionnez et repositionnez selon vos besoins. Cliquez sur Appliquer la signature et téléchargez le PDF signé.',
      'Quand signer un PDF en ligne',
      'La signature PDF en ligne est utile pour signer des contrats, accords, formulaires d\'autorisation, documents de consentement et tout papier nécessitant une signature personnelle. Elle élimine le processus impression-signature-scan, économisant du temps pour les approbations documentaires courantes, notamment en télétravail.',
      'Pourquoi signer avec FusionPDF',
      'FusionPDF ajoute les signatures entièrement dans votre navigateur — votre document et vos données de signature ne quittent jamais votre appareil. L\'outil est gratuit, ne requiert aucun compte et fonctionne sur ordinateur et mobile incluant les écrans tactiles. Les signatures sont intégrées directement dans le contenu de la page PDF.',
    ),
  },

  'unlock': {
    'en': blk(
      'Unlock PDF Free Online — Remove Password from PDF Instantly',
      'FusionPDF\'s PDF unlock tool removes the open password from a password-protected PDF, giving you unrestricted access to a document you have the right to open. Enter the password once, and the tool produces a password-free copy you can open anytime without re-entering credentials.',
      'How to Unlock a PDF',
      'Drop your password-protected PDF into the upload area. Enter the current password when prompted. The tool verifies the password, decrypts the document using PDF-lib, and produces an unlocked copy with no password requirement. Click Download and save the unlocked PDF — the original protected file is not modified.',
      'When to Unlock a PDF',
      'Unlocking a PDF is useful when you have the password but want a copy you can open without entering it every time, when you need to edit or print a permissions-protected document you own, or when archiving a document that was protected by a colleague who has since left and shared the password before going.',
      'Why Unlock PDFs with FusionPDF',
      'FusionPDF decrypts PDFs locally in your browser — your password and document content never leave your device. The tool is free, requires no account, and works on any device. It only removes protection from documents you provide the correct password for — it cannot bypass unknown passwords.',
    ),
    'fr': blk(
      'Déverrouiller un PDF en ligne gratuitement — Supprimer le mot de passe d\'un PDF',
      'L\'outil de déverrouillage de FusionPDF supprime le mot de passe d\'ouverture d\'un PDF protégé, vous donnant un accès sans restriction à un document que vous avez le droit d\'ouvrir. Saisissez le mot de passe une fois et l\'outil produit une copie sans mot de passe que vous pouvez ouvrir à tout moment.',
      'Comment déverrouiller un PDF',
      'Déposez votre PDF protégé par mot de passe dans la zone de dépôt. Saisissez le mot de passe actuel lorsque demandé. L\'outil vérifie le mot de passe, déchiffre le document via PDF-lib et produit une copie déverrouillée sans exigence de mot de passe. Téléchargez le PDF déverrouillé — le fichier original protégé n\'est pas modifié.',
      'Quand déverrouiller un PDF',
      'Le déverrouillage est utile lorsque vous avez le mot de passe mais souhaitez une copie ouvrable sans le saisir à chaque fois, lorsque vous devez modifier ou imprimer un document protégé dont vous êtes propriétaire, ou pour archiver un document protégé par un collègue qui vous a communiqué le mot de passe.',
      'Pourquoi déverrouiller avec FusionPDF',
      'FusionPDF déchiffre les PDF localement dans votre navigateur — votre mot de passe et le contenu du document ne quittent jamais votre appareil. L\'outil est gratuit, ne requiert aucun compte et fonctionne sur tous les appareils. Il ne supprime la protection que des documents pour lesquels vous fournissez le bon mot de passe.',
    ),
  },

  'watermark': {
    'en': blk(
      'Add Watermark to PDF Free Online — Stamp Text or Image on Every Page',
      'FusionPDF\'s watermark tool lets you add a text or image watermark to every page of a PDF directly in your browser. Choose the watermark text, font, opacity, rotation, and position. Use it to mark documents as "DRAFT", "CONFIDENTIAL", or "SAMPLE", or to brand content with your company name or logo.',
      'How to Add a Watermark to a PDF',
      'Upload your PDF and choose watermark type: text or image. For text watermarks, enter the text, choose font size, color, opacity, and rotation angle. For image watermarks, upload a PNG or JPG and set the position and opacity. Click Add Watermark and download the watermarked PDF immediately.',
      'When to Add a Watermark to a PDF',
      'Watermarks are useful when sharing draft documents that should not be treated as final, distributing sample content to prevent unauthorized use, branding PDFs with a company name or logo before client distribution, marking sensitive documents as "CONFIDENTIAL", or adding copyright notices to publicly shared content.',
      'Why Add Watermarks with FusionPDF',
      'FusionPDF applies watermarks entirely in your browser using PDF-lib — your document never reaches a server. The tool is free, supports both text and image watermarks, and works on any device without an account. Watermarks are rendered as PDF content, visible in all viewers and compatible with all PDF readers.',
    ),
    'fr': blk(
      'Ajouter un filigrane à un PDF en ligne gratuitement — Tamponner texte ou image sur chaque page',
      'L\'outil de filigrane de FusionPDF vous permet d\'ajouter un filigrane texte ou image à chaque page d\'un PDF directement dans votre navigateur. Choisissez le texte, la police, l\'opacité, la rotation et la position. Utilisez-le pour marquer des documents comme "BROUILLON", "CONFIDENTIEL" ou "EXEMPLE".',
      'Comment ajouter un filigrane à un PDF',
      'Importez votre PDF et choisissez le type de filigrane : texte ou image. Pour les filigranes texte, saisissez le texte, choisissez la taille de police, la couleur, l\'opacité et l\'angle de rotation. Pour les filigranes image, importez un PNG ou JPG et définissez la position et l\'opacité. Cliquez sur Ajouter le filigrane.',
      'Quand ajouter un filigrane à un PDF',
      'Les filigranes sont utiles pour partager des brouillons qui ne doivent pas être traités comme définitifs, distribuer des exemples pour éviter une utilisation non autorisée, identifier des PDF avec un nom d\'entreprise ou logo avant distribution client, marquer des documents sensibles comme "CONFIDENTIEL", ou ajouter des mentions de droits d\'auteur.',
      'Pourquoi utiliser FusionPDF pour les filigranes',
      'FusionPDF applique les filigranes entièrement dans votre navigateur via PDF-lib — votre document n\'atteint jamais un serveur. L\'outil est gratuit, prend en charge les filigranes texte et image, et fonctionne sur tous les appareils sans compte. Les filigranes sont rendus comme contenu PDF, visibles dans tous les lecteurs.',
    ),
  },

  'word-to-pdf': {
    'en': blk(
      'Word to PDF Converter Free Online — Convert DOCX to PDF in Seconds',
      'FusionPDF\'s Word to PDF converter transforms DOCX and DOC files into PDF documents directly in your browser — no Microsoft Word or LibreOffice required. Text, headings, tables, lists, and basic formatting are preserved in the output PDF, ready to share or submit.',
      'How to Convert Word to PDF',
      'Drop your DOCX or DOC file into the upload area. The tool reads the document using mammoth.js and renders the content as a formatted PDF page via jsPDF. Click Convert and download your PDF immediately — paragraph styles, bold, italic, headings, and tables are carried across into the PDF output.',
      'When to Convert Word to PDF',
      'Converting Word to PDF is essential when sharing documents with people who don\'t have Microsoft Word, when submitting files to institutions or clients that require PDF format, when preserving the document layout for printing, when archiving files in a format-agnostic format, or when preventing others from editing the content.',
      'Why Convert Word to PDF with FusionPDF',
      'FusionPDF converts Word documents entirely in your browser using mammoth.js — your document never leaves your device. The tool is free, requires no Microsoft Office license, and works on any device without installation. The output PDF is ready to share immediately with layout and formatting preserved.',
    ),
    'fr': blk(
      'Convertir Word en PDF en ligne gratuitement — Transformer DOCX en PDF en quelques secondes',
      'Le convertisseur Word vers PDF de FusionPDF transforme les fichiers DOCX et DOC en documents PDF directement dans votre navigateur — sans Microsoft Word ni LibreOffice. Le texte, les titres, les tableaux, les listes et la mise en forme de base sont préservés dans le PDF de sortie.',
      'Comment convertir Word en PDF',
      'Déposez votre fichier DOCX ou DOC dans la zone de dépôt. L\'outil lit le document via mammoth.js et rend le contenu en page PDF formatée via jsPDF. Cliquez sur Convertir et téléchargez votre PDF immédiatement — styles de paragraphe, gras, italique, titres et tableaux sont transférés dans le PDF.',
      'Quand convertir Word en PDF',
      'La conversion Word vers PDF est essentielle pour partager des documents avec des personnes sans Microsoft Word, soumettre des fichiers à des institutions ou clients exigeant le format PDF, préserver la mise en page pour l\'impression, archiver des fichiers dans un format universel, ou empêcher la modification du contenu.',
      'Pourquoi convertir avec FusionPDF',
      'FusionPDF convertit les documents Word entièrement dans votre navigateur via mammoth.js — votre document ne quitte jamais votre appareil. L\'outil est gratuit, ne requiert aucune licence Microsoft Office, et fonctionne sur tous les appareils sans installation. Le PDF de sortie est immédiatement prêt à partager.',
    ),
  },
}


def make_block(data, lang_class):
    d = data
    return f'''  <div class="tool-seo-lang {lang_class}">
    <div class="tool-seo-block">
      <h2>{d["h2"]}</h2>
      <p>{d["p1"]}</p>
    </div>
    <div class="tool-seo-block">
      <h3>{d["h3a"]}</h3>
      <p>{d["p2"]}</p>
      <h3>{d["h3b"]}</h3>
      <p>{d["p3"]}</p>
      <h3>{d["h3c"]}</h3>
      <p>{d["p4"]}</p>
    </div>
  </div>'''


def inject(tool):
    path = BASE / f'{tool}.html'
    if not path.exists():
        print(f'SKIP (no file): {tool}')
        return
    html = path.read_text(encoding='utf-8')
    if '<section class="tool-seo">' in html:
        print(f'SKIP (already injected): {tool}')
        return
    marker = '<div id="faqSection">'
    if marker not in html:
        print(f'SKIP (no marker): {tool}')
        return
    data = CONTENT.get(tool)
    if not data:
        print(f'SKIP (no content): {tool}')
        return
    en_block = make_block(data['en'], 'lang-en')
    fr_block = make_block(data['fr'], 'lang-fr')
    section = f'\n<section class="tool-seo">\n<div class="tool-seo-inner">\n{en_block}\n{fr_block}\n</div>\n</section>\n\n'
    html = html.replace(marker, section + marker)
    path.write_text(html, encoding='utf-8')
    print(f'OK: {tool}')


for tool in CONTENT:
    inject(tool)

print('\nDone.')
