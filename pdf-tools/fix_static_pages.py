import re

with open(r'C:\Documents\pdf-tools\js\lang.js', 'r', encoding='utf-8') as f:
    js = f.read()

# ===== FR additions =====
fr_add = """
    /* STATIC PAGES */
    legal_lang_notice: 'Cette page est uniquement disponible en français.',
    legal_mentions_h1: 'Mentions légales',
    legal_privacy_h1: 'Politique de confidentialité',
    legal_terms_h1: "Conditions générales d'utilisation",
    contact_title: 'Nous contacter',
    contact_sub: 'Une question, un bug, une suggestion ? On vous répond généralement sous 48h.',
    contact_form_title: 'Envoyer un message',
    contact_name: 'Nom', contact_name_ph: 'Votre nom',
    contact_email_label: 'Adresse e-mail', contact_email_ph: 'votre@email.com',
    contact_subject_label: 'Sujet',
    contact_subj_bug: 'Signaler un bug', contact_subj_idea: "Suggestion / idée d'outil",
    contact_subj_q: 'Question générale', contact_subj_legal: 'Question légale / RGPD', contact_subj_other: 'Autre',
    contact_msg_label: 'Message', contact_msg_ph: 'Décrivez votre demande en détail…',
    contact_send_btn: 'Envoyer le message',
    contact_sent_msg: 'Message envoyé !',
    contact_reply_prefix: 'Nous vous répondrons à', contact_reply_suffix: 'sous 48h.',
    contact_hint_title: 'Avant de nous contacter',
    contact_hint_p: 'Consultez d\\'abord notre <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — votre question y est peut-être déjà répondue. Pour les bugs, précisez votre navigateur et système d\\'exploitation.',
    about_hero_sub: 'Des outils PDF puissants, gratuits et 100% privés. Tout se passe dans votre navigateur — vos fichiers ne quittent jamais votre appareil.',
    about_mission_title: 'Notre mission',
    about_mission_p1: 'FusionPDF est né d\\'un constat simple : les meilleurs outils PDF en ligne sont soit payants, soit intrusifs, soit gourmands en données personnelles. Nous avons voulu créer une alternative : un service <strong>entièrement gratuit</strong>, <strong>sans inscription</strong>, <strong>sans publicité agressive</strong> et surtout <strong>sans aucun upload de vos fichiers</strong>.',
    about_mission_p2: 'Tout le traitement se fait dans votre navigateur grâce aux technologies web modernes. Résultat : rapidité maximale, confidentialité totale, zéro friction.',
    about_v1_title: '100% privé', about_v1_text: 'Vos fichiers ne quittent jamais votre appareil. Zéro upload, zéro serveur.',
    about_v2_title: 'Gratuit pour toujours', about_v2_text: 'Aucun abonnement, aucune limite de pages, aucun compte requis.',
    about_v3_title: 'Instantané', about_v3_text: "Le traitement s'effectue en temps réel dans votre navigateur, sans attente.",
    about_v4_title: 'Open source', about_v4_text: 'Code transparent, auditable, construit sur des bibliothèques open source reconnues.',
    about_tools_title: '25 outils à votre disposition',
    about_tools_p: 'FusionPDF propose une suite complète pour gérer tous vos besoins PDF quotidiens : fusion, division, compression, rotation, conversion depuis Word ou Excel, signature, filigrane, numérotation de pages, et bien plus.',
    about_tools_link: 'Voir tous les outils →',
    about_tech_title: 'Technologies utilisées',
    about_bug_title: 'Un bug ? Une idée ?',
    about_bug_text: "FusionPDF est un projet en constante évolution. Vos retours nous aident à l'améliorer.",
    about_bug_btn: 'Nous contacter',
    faq_page_title: 'Questions fréquentes',
    faq_page_sub: 'Tout ce que vous devez savoir sur FusionPDF',
    faq_q1: 'Mes fichiers sont-ils en sécurité ?',
    faq_a1: 'Oui, totalement. FusionPDF traite vos fichiers <strong>directement dans votre navigateur</strong>. Aucun fichier n\\'est jamais envoyé sur un serveur. Vos documents restent sur votre appareil à tout moment.',
    faq_q2: "C'est vraiment gratuit ? Il y a une limite ?",
    faq_a2: "Oui, entièrement gratuit et sans limite. Pas de plan premium, pas de quota de pages, pas d'abonnement. Vous pouvez utiliser tous les outils autant de fois que vous voulez.",
    faq_q3: 'Quels formats de fichiers sont supportés ?',
    faq_a3: 'FusionPDF supporte les formats suivants :<ul style="margin-top:8px"><li><strong>PDF</strong> — tous les outils PDF (fusion, division, compression, rotation, etc.)</li><li><strong>Images</strong> — JPG, PNG, WEBP</li><li><strong>Word</strong> — .docx</li><li><strong>Excel</strong> — .xlsx, .xls, .ods, .csv</li></ul>',
    faq_q4: 'Pourquoi le service est-il gratuit ?',
    faq_a4: "FusionPDF est un projet open source développé pour rendre les outils PDF accessibles à tous. Comme le traitement se passe dans votre navigateur, les coûts d'infrastructure sont très faibles.",
    faq_q5: 'Puis-je utiliser FusionPDF sur mobile ?',
    faq_a5: 'Oui, FusionPDF est entièrement responsive et fonctionne sur smartphone et tablette. Certains outils intensifs peuvent être plus lents sur mobile.',
    faq_q6: 'Quelle est la taille maximale des fichiers ?',
    faq_a6: "Il n'y a pas de limite imposée par FusionPDF. La limite réelle dépend de la mémoire disponible dans votre navigateur. Pour des PDF très volumineux, nous recommandons un ordinateur.",
    faq_q7: 'Le site fonctionne-t-il sans connexion internet ?',
    faq_a7: 'Une connexion internet est nécessaire au premier chargement pour télécharger les bibliothèques JavaScript. Une fois chargée, le traitement ne nécessite plus de connexion.',
    faq_q8: 'Mes PDF protégés par mot de passe peuvent-ils être traités ?',
    faq_a8: "La plupart des outils tentent d'ouvrir les PDF protégés. L'outil <a href=\\"unlock.html\\">Déverrouiller PDF</a> vous permet de supprimer le mot de passe si vous le connaissez.",
    faq_q9: 'La qualité des PDF est-elle préservée ?',
    faq_a9: 'Oui, pour la plupart des opérations (fusion, division, rotation, réorganisation, etc.), la qualité originale est préservée à 100% car les pages sont copiées sans réencodage. Seule la compression réduit intentionnellement la qualité.',
    faq_q10: 'Je rencontre un problème, que faire ?',
    faq_a10: 'Essayez d\\'abord de recharger la page. Si le problème persiste, vérifiez que votre navigateur est à jour. Si l\\'erreur continue, <a href="contact.html">contactez-nous</a> en décrivant votre problème.',
"""

js = js.replace(
    "  trust_free_title: '100% Gratuit', trust_free_desc: 'Tous les outils, sans inscription, sans limite. Pour toujours.',\n  },\n  en: {",
    "  trust_free_title: '100% Gratuit', trust_free_desc: 'Tous les outils, sans inscription, sans limite. Pour toujours.'," + fr_add + "  },\n  en: {"
)

# ===== EN additions =====
en_add = """
    /* STATIC PAGES */
    legal_lang_notice: 'This page is only available in French.',
    legal_mentions_h1: 'Legal Notice',
    legal_privacy_h1: 'Privacy Policy',
    legal_terms_h1: 'Terms of Use',
    contact_title: 'Contact Us',
    contact_sub: 'A question, bug report, or suggestion? We typically reply within 48 hours.',
    contact_form_title: 'Send a message',
    contact_name: 'Name', contact_name_ph: 'Your name',
    contact_email_label: 'Email address', contact_email_ph: 'you@email.com',
    contact_subject_label: 'Subject',
    contact_subj_bug: 'Report a bug', contact_subj_idea: 'Suggestion / tool idea',
    contact_subj_q: 'General question', contact_subj_legal: 'Legal / GDPR question', contact_subj_other: 'Other',
    contact_msg_label: 'Message', contact_msg_ph: 'Describe your request in detail…',
    contact_send_btn: 'Send message',
    contact_sent_msg: 'Message sent!',
    contact_reply_prefix: "We'll reply to", contact_reply_suffix: 'within 48 hours.',
    contact_hint_title: 'Before contacting us',
    contact_hint_p: 'Check our <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> first — your question may already be answered. For bugs, please include your browser and operating system.',
    about_hero_sub: 'Powerful, free and 100% private PDF tools. Everything happens in your browser — your files never leave your device.',
    about_mission_title: 'Our mission',
    about_mission_p1: 'FusionPDF was born from a simple observation: the best online PDF tools are either paid, intrusive, or data-hungry. We wanted to create an alternative: a service that is <strong>completely free</strong>, <strong>no sign-up required</strong>, <strong>no aggressive ads</strong>, and most importantly <strong>no file uploads</strong>.',
    about_mission_p2: 'All processing happens in your browser using modern web technologies. The result: maximum speed, total privacy, zero friction.',
    about_v1_title: '100% Private', about_v1_text: 'Your files never leave your device. Zero uploads, zero servers.',
    about_v2_title: 'Free forever', about_v2_text: 'No subscription, no page limits, no account required.',
    about_v3_title: 'Instant', about_v3_text: 'Processing happens in real time in your browser, with no waiting.',
    about_v4_title: 'Open source', about_v4_text: 'Transparent, auditable code, built on recognized open source libraries.',
    about_tools_title: '25 tools at your disposal',
    about_tools_p: 'FusionPDF offers a complete suite to handle all your daily PDF needs: merging, splitting, compression, rotation, conversion from Word or Excel, signing, watermarking, page numbering, and much more.',
    about_tools_link: 'View all tools →',
    about_tech_title: 'Technologies used',
    about_bug_title: 'Found a bug? Have an idea?',
    about_bug_text: 'FusionPDF is a constantly evolving project. Your feedback helps us improve.',
    about_bug_btn: 'Contact us',
    faq_page_title: 'Frequently Asked Questions',
    faq_page_sub: 'Everything you need to know about FusionPDF',
    faq_q1: 'Are my files safe?',
    faq_a1: 'Yes, completely. FusionPDF processes your files <strong>directly in your browser</strong>. No file is ever sent to a server. Your documents remain on your device at all times and are automatically cleared from memory when you close or refresh the page.',
    faq_q2: 'Is it really free? Are there any limits?',
    faq_a2: 'Yes, completely free with no limits. No premium plan, no page quotas, no subscription. You can use all tools as many times as you want, without creating an account.',
    faq_q3: 'What file formats are supported?',
    faq_a3: 'FusionPDF supports the following formats:<ul style="margin-top:8px"><li><strong>PDF</strong> — all PDF tools (merge, split, compress, rotate, etc.)</li><li><strong>Images</strong> — JPG, PNG, WEBP for conversion to PDF</li><li><strong>Word</strong> — .docx for conversion to PDF</li><li><strong>Excel</strong> — .xlsx, .xls, .ods, .csv for conversion to PDF</li></ul>',
    faq_q4: 'Why is the service free?',
    faq_a4: 'FusionPDF is an open source project developed to make PDF tools accessible to everyone. Since processing happens in your browser, infrastructure costs are minimal.',
    faq_q5: 'Can I use FusionPDF on mobile?',
    faq_a5: 'Yes, FusionPDF is fully responsive and works on smartphones and tablets. Some intensive tools may be slower on mobile due to hardware limitations.',
    faq_q6: 'What is the maximum file size?',
    faq_a6: 'FusionPDF does not impose any limit. The actual limit depends on the memory available in your browser and device. For very large PDFs, we recommend using a desktop computer.',
    faq_q7: 'Does the site work without an internet connection?',
    faq_a7: 'An internet connection is required on first page load to download the JavaScript libraries. Once the page is loaded, processing your files no longer requires an active connection.',
    faq_q8: 'Can password-protected PDFs be processed?',
    faq_a8: 'Most tools attempt to open protected PDFs by bypassing read restrictions. The <a href="unlock.html">Unlock PDF</a> tool lets you remove a password from a PDF if you know the current password.',
    faq_q9: 'Is the PDF quality preserved?',
    faq_a9: 'Yes, for most operations (merging, splitting, rotating, reordering, etc.), original quality is preserved 100% since pages are copied as-is without re-encoding. Only compression intentionally reduces quality.',
    faq_q10: "I'm having a problem, what should I do?",
    faq_a10: 'First try reloading the page. If the problem persists, make sure your browser is up to date (recent Chrome, Firefox, Edge, or Safari). If the error continues, <a href="contact.html">contact us</a> describing your issue.',
"""

js = js.replace(
    "  trust_free_title: '100% Free', trust_free_desc: 'All tools, no sign-up, no limits. Forever.',\n  }\n};",
    "  trust_free_title: '100% Free', trust_free_desc: 'All tools, no sign-up, no limits. Forever.'," + en_add + "  }\n};"
)

# ===== ES additions =====
es_add = """
  /* STATIC PAGES */
  legal_lang_notice: 'Esta página solo está disponible en francés.',
  legal_mentions_h1: 'Aviso legal',
  legal_privacy_h1: 'Política de privacidad',
  legal_terms_h1: 'Términos de uso',
  contact_title: 'Contáctanos',
  contact_sub: '¿Una pregunta, un bug o una sugerencia? Te respondemos en menos de 48h.',
  contact_form_title: 'Enviar un mensaje',
  contact_name: 'Nombre', contact_name_ph: 'Tu nombre',
  contact_email_label: 'Correo electrónico', contact_email_ph: 'tu@email.com',
  contact_subject_label: 'Asunto',
  contact_subj_bug: 'Reportar un bug', contact_subj_idea: 'Sugerencia / idea de herramienta',
  contact_subj_q: 'Pregunta general', contact_subj_legal: 'Pregunta legal / RGPD', contact_subj_other: 'Otro',
  contact_msg_label: 'Mensaje', contact_msg_ph: 'Describe tu solicitud en detalle…',
  contact_send_btn: 'Enviar mensaje',
  contact_sent_msg: '¡Mensaje enviado!',
  contact_reply_prefix: 'Te responderemos a', contact_reply_suffix: 'en menos de 48h.',
  contact_hint_title: 'Antes de contactarnos',
  contact_hint_p: 'Consulta primero nuestra <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — tu pregunta puede estar ya respondida. Para bugs, indica tu navegador y sistema operativo.',
  about_hero_sub: 'Herramientas PDF potentes, gratuitas y 100% privadas. Todo ocurre en tu navegador — tus archivos nunca salen de tu dispositivo.',
  about_mission_title: 'Nuestra misión',
  about_mission_p1: 'FusionPDF nació de una observación simple: las mejores herramientas PDF en línea son de pago, intrusivas o hambrientas de datos. Quisimos crear una alternativa: un servicio <strong>completamente gratuito</strong>, <strong>sin registro</strong>, <strong>sin anuncios agresivos</strong> y sobre todo <strong>sin subir tus archivos</strong>.',
  about_mission_p2: 'Todo el procesamiento ocurre en tu navegador usando tecnologías web modernas. Resultado: máxima velocidad, total privacidad, cero fricción.',
  about_v1_title: '100% Privado', about_v1_text: 'Tus archivos nunca salen de tu dispositivo. Cero subidas, cero servidores.',
  about_v2_title: 'Gratis para siempre', about_v2_text: 'Sin suscripción, sin límites de páginas, sin cuenta requerida.',
  about_v3_title: 'Instantáneo', about_v3_text: 'El procesamiento ocurre en tiempo real en tu navegador, sin esperas.',
  about_v4_title: 'Código abierto', about_v4_text: 'Código transparente y auditable, construido sobre librerías open source reconocidas.',
  about_tools_title: '25 herramientas a tu disposición',
  about_tools_p: 'FusionPDF ofrece una suite completa para todas tus necesidades PDF: fusión, división, compresión, rotación, conversión desde Word o Excel, firma, marca de agua, numeración de páginas, y mucho más.',
  about_tools_link: 'Ver todas las herramientas →',
  about_tech_title: 'Tecnologías utilizadas',
  about_bug_title: '¿Encontraste un bug? ¿Tienes una idea?',
  about_bug_text: 'FusionPDF es un proyecto en constante evolución. Tu feedback nos ayuda a mejorar.',
  about_bug_btn: 'Contáctanos',
  faq_page_title: 'Preguntas frecuentes',
  faq_page_sub: 'Todo lo que necesitas saber sobre FusionPDF',
  faq_q1: '¿Mis archivos están seguros?',
  faq_a1: 'Sí, completamente. FusionPDF procesa tus archivos <strong>directamente en tu navegador</strong>. Ningún archivo se envía jamás a un servidor. Tus documentos permanecen en tu dispositivo en todo momento.',
  faq_q2: '¿Es realmente gratuito? ¿Hay límites?',
  faq_a2: 'Sí, completamente gratuito y sin límites. Sin plan premium, sin cuotas de páginas, sin suscripción. Puedes usar todas las herramientas tantas veces como quieras.',
  faq_q3: '¿Qué formatos de archivo son compatibles?',
  faq_a3: 'FusionPDF admite los siguientes formatos:<ul style="margin-top:8px"><li><strong>PDF</strong> — todas las herramientas PDF</li><li><strong>Imágenes</strong> — JPG, PNG, WEBP</li><li><strong>Word</strong> — .docx</li><li><strong>Excel</strong> — .xlsx, .xls, .ods, .csv</li></ul>',
  faq_q4: '¿Por qué el servicio es gratuito?',
  faq_a4: 'FusionPDF es un proyecto open source para hacer las herramientas PDF accesibles a todos. Como el procesamiento ocurre en tu navegador, los costos de infraestructura son mínimos.',
  faq_q5: '¿Puedo usar FusionPDF en móvil?',
  faq_a5: 'Sí, FusionPDF es completamente responsive y funciona en smartphones y tablets. Algunas herramientas intensivas pueden ser más lentas en móvil.',
  faq_q6: '¿Cuál es el tamaño máximo de archivo?',
  faq_a6: 'FusionPDF no impone ningún límite. El límite real depende de la memoria disponible en tu navegador. Para PDFs muy grandes, recomendamos usar un ordenador.',
  faq_q7: '¿Funciona el sitio sin conexión a internet?',
  faq_a7: 'Se necesita conexión al cargar la página por primera vez. Una vez cargada, el procesamiento no requiere conexión activa.',
  faq_q8: '¿Se pueden procesar PDFs protegidos con contraseña?',
  faq_a8: 'La mayoría de herramientas intentan abrir PDFs protegidos. La herramienta <a href="unlock.html">Desbloquear PDF</a> te permite eliminar la contraseña si la conoces.',
  faq_q9: '¿Se preserva la calidad del PDF?',
  faq_a9: 'Sí, para la mayoría de operaciones la calidad original se preserva al 100% ya que las páginas se copian sin recodificación. Solo la compresión reduce intencionalmente la calidad.',
  faq_q10: 'Tengo un problema, ¿qué hago?',
  faq_a10: 'Primero intenta recargar la página. Si el problema persiste, verifica que tu navegador esté actualizado. Si el error continúa, <a href="contact.html">contáctanos</a> describiendo tu problema.',
"""

js = js.replace(
    "  il_drop1: 'Arrastra el 1er PDF aquí', il_drop2: 'Arrastra el 2º PDF aquí',\n};",
    "  il_drop1: 'Arrastra el 1er PDF aquí', il_drop2: 'Arrastra el 2º PDF aquí'," + es_add + "\n};"
)

# ===== DE additions =====
de_add = """
  /* STATIC PAGES */
  legal_lang_notice: 'Diese Seite ist nur auf Französisch verfügbar.',
  legal_mentions_h1: 'Impressum',
  legal_privacy_h1: 'Datenschutzrichtlinie',
  legal_terms_h1: 'Nutzungsbedingungen',
  contact_title: 'Kontakt',
  contact_sub: 'Eine Frage, ein Bug oder ein Vorschlag? Wir antworten in der Regel innerhalb von 48 Stunden.',
  contact_form_title: 'Nachricht senden',
  contact_name: 'Name', contact_name_ph: 'Dein Name',
  contact_email_label: 'E-Mail-Adresse', contact_email_ph: 'du@email.de',
  contact_subject_label: 'Betreff',
  contact_subj_bug: 'Bug melden', contact_subj_idea: 'Vorschlag / Werkzeugidee',
  contact_subj_q: 'Allgemeine Frage', contact_subj_legal: 'Rechtliche / DSGVO-Frage', contact_subj_other: 'Sonstiges',
  contact_msg_label: 'Nachricht', contact_msg_ph: 'Beschreibe dein Anliegen im Detail…',
  contact_send_btn: 'Nachricht senden',
  contact_sent_msg: 'Nachricht gesendet!',
  contact_reply_prefix: 'Wir antworten auf', contact_reply_suffix: 'innerhalb von 48 Stunden.',
  contact_hint_title: 'Vor dem Kontaktieren',
  contact_hint_p: 'Schau zuerst in unsere <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — deine Frage ist vielleicht schon beantwortet. Für Bugs gib bitte deinen Browser und dein Betriebssystem an.',
  about_hero_sub: 'Leistungsstarke, kostenlose und 100% private PDF-Werkzeuge. Alles passiert in deinem Browser — deine Dateien verlassen nie dein Gerät.',
  about_mission_title: 'Unsere Mission',
  about_mission_p1: 'FusionPDF entstand aus einer einfachen Beobachtung: Die besten Online-PDF-Tools sind entweder kostenpflichtig, aufdringlich oder datenhungrig. Wir wollten eine Alternative schaffen: einen <strong>völlig kostenlosen</strong> Dienst, <strong>ohne Registrierung</strong>, <strong>ohne aggressive Werbung</strong> und vor allem <strong>ohne Datei-Uploads</strong>.',
  about_mission_p2: 'Die gesamte Verarbeitung erfolgt in deinem Browser mit modernen Web-Technologien. Das Ergebnis: maximale Geschwindigkeit, vollständige Privatsphäre, kein Aufwand.',
  about_v1_title: '100% Privat', about_v1_text: 'Deine Dateien verlassen nie dein Gerät. Kein Upload, kein Server.',
  about_v2_title: 'Dauerhaft kostenlos', about_v2_text: 'Kein Abonnement, keine Seitenlimits, kein Konto erforderlich.',
  about_v3_title: 'Sofort', about_v3_text: 'Verarbeitung in Echtzeit in deinem Browser, ohne Wartezeit.',
  about_v4_title: 'Open Source', about_v4_text: 'Transparenter, prüfbarer Code, basierend auf anerkannten Open-Source-Bibliotheken.',
  about_tools_title: '25 Werkzeuge zur Verfügung',
  about_tools_p: 'FusionPDF bietet eine komplette Suite für alle täglichen PDF-Bedürfnisse: Zusammenführen, Teilen, Komprimieren, Drehen, Konvertierung aus Word oder Excel, Unterschrift, Wasserzeichen, Seitennummerierung und vieles mehr.',
  about_tools_link: 'Alle Werkzeuge anzeigen →',
  about_tech_title: 'Verwendete Technologien',
  about_bug_title: 'Bug gefunden? Idee?',
  about_bug_text: 'FusionPDF ist ein ständig wachsendes Projekt. Dein Feedback hilft uns, es zu verbessern.',
  about_bug_btn: 'Kontakt aufnehmen',
  faq_page_title: 'Häufig gestellte Fragen',
  faq_page_sub: 'Alles, was du über FusionPDF wissen musst',
  faq_q1: 'Sind meine Dateien sicher?',
  faq_a1: 'Ja, vollständig. FusionPDF verarbeitet deine Dateien <strong>direkt in deinem Browser</strong>. Keine Datei wird je an einen Server gesendet. Deine Dokumente bleiben jederzeit auf deinem Gerät.',
  faq_q2: 'Ist es wirklich kostenlos? Gibt es Limits?',
  faq_a2: 'Ja, vollständig kostenlos und ohne Limits. Kein Premium-Plan, keine Seitenkontingente, kein Abonnement. Du kannst alle Werkzeuge so oft nutzen, wie du möchtest.',
  faq_q3: 'Welche Dateiformate werden unterstützt?',
  faq_a3: 'FusionPDF unterstützt folgende Formate:<ul style="margin-top:8px"><li><strong>PDF</strong> — alle PDF-Werkzeuge</li><li><strong>Bilder</strong> — JPG, PNG, WEBP</li><li><strong>Word</strong> — .docx</li><li><strong>Excel</strong> — .xlsx, .xls, .ods, .csv</li></ul>',
  faq_q4: 'Warum ist der Dienst kostenlos?',
  faq_a4: 'FusionPDF ist ein Open-Source-Projekt, um PDF-Werkzeuge für alle zugänglich zu machen. Da die Verarbeitung in deinem Browser stattfindet, sind die Infrastrukturkosten minimal.',
  faq_q5: 'Kann ich FusionPDF auf dem Handy nutzen?',
  faq_a5: 'Ja, FusionPDF ist vollständig responsive und funktioniert auf Smartphones und Tablets. Einige intensive Werkzeuge können auf Mobilgeräten langsamer sein.',
  faq_q6: 'Was ist die maximale Dateigröße?',
  faq_a6: 'FusionPDF setzt kein Limit. Das tatsächliche Limit hängt vom verfügbaren Speicher in deinem Browser ab. Für sehr große PDFs empfehlen wir einen Desktop-Computer.',
  faq_q7: 'Funktioniert die Website ohne Internetverbindung?',
  faq_a7: 'Eine Internetverbindung wird beim ersten Laden der Seite benötigt. Sobald die Seite geladen ist, benötigt die Verarbeitung keine aktive Verbindung mehr.',
  faq_q8: 'Können passwortgeschützte PDFs verarbeitet werden?',
  faq_a8: 'Die meisten Werkzeuge versuchen, geschützte PDFs zu öffnen. Das <a href="unlock.html">PDF entsperren</a>-Werkzeug ermöglicht es, das Passwort zu entfernen, wenn du es kennst.',
  faq_q9: 'Wird die PDF-Qualität erhalten?',
  faq_a9: 'Ja, bei den meisten Operationen wird die Originalqualität zu 100% erhalten, da Seiten ohne Neukodierung kopiert werden. Nur die Komprimierung reduziert die Qualität absichtlich.',
  faq_q10: 'Ich habe ein Problem, was soll ich tun?',
  faq_a10: 'Versuche zunächst, die Seite neu zu laden. Wenn das Problem weiterhin besteht, stelle sicher, dass dein Browser aktuell ist. Wenn der Fehler anhält, <a href="contact.html">kontaktiere uns</a>.',
"""

js = js.replace(
    "  il_drop1: '1. PDF hier ablegen', il_drop2: '2. PDF hier ablegen', il_success: 'PDFs kombiniert.',\n};",
    "  il_drop1: '1. PDF hier ablegen', il_drop2: '2. PDF hier ablegen', il_success: 'PDFs kombiniert.'," + de_add + "\n};"
)

# ===== PT additions =====
pt_add = """
  /* STATIC PAGES */
  legal_lang_notice: 'Esta página está disponível apenas em francês.',
  legal_mentions_h1: 'Avisos legais',
  legal_privacy_h1: 'Política de privacidade',
  legal_terms_h1: 'Termos de utilização',
  contact_title: 'Contacta-nos',
  contact_sub: 'Uma questão, um bug ou uma sugestão? Respondemos geralmente em menos de 48h.',
  contact_form_title: 'Enviar uma mensagem',
  contact_name: 'Nome', contact_name_ph: 'O teu nome',
  contact_email_label: 'Endereço de e-mail', contact_email_ph: 'tu@email.pt',
  contact_subject_label: 'Assunto',
  contact_subj_bug: 'Reportar um bug', contact_subj_idea: 'Sugestão / ideia de ferramenta',
  contact_subj_q: 'Questão geral', contact_subj_legal: 'Questão legal / RGPD', contact_subj_other: 'Outro',
  contact_msg_label: 'Mensagem', contact_msg_ph: 'Descreve o teu pedido em detalhe…',
  contact_send_btn: 'Enviar mensagem',
  contact_sent_msg: 'Mensagem enviada!',
  contact_reply_prefix: 'Responderemos a', contact_reply_suffix: 'em menos de 48h.',
  contact_hint_title: 'Antes de nos contactar',
  contact_hint_p: 'Consulta primeiro o nosso <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — a tua questão pode já estar respondida. Para bugs, indica o teu browser e sistema operativo.',
  about_hero_sub: 'Ferramentas PDF poderosas, gratuitas e 100% privadas. Tudo acontece no teu browser — os teus ficheiros nunca saem do teu dispositivo.',
  about_mission_title: 'A nossa missão',
  about_mission_p1: 'O FusionPDF nasceu de uma observação simples: as melhores ferramentas PDF online são pagas, intrusivas ou consomem dados. Quisemos criar uma alternativa: um serviço <strong>completamente gratuito</strong>, <strong>sem registo</strong>, <strong>sem publicidade agressiva</strong> e acima de tudo <strong>sem upload dos teus ficheiros</strong>.',
  about_mission_p2: 'Todo o processamento ocorre no teu browser usando tecnologias web modernas. Resultado: velocidade máxima, privacidade total, zero fricção.',
  about_v1_title: '100% Privado', about_v1_text: 'Os teus ficheiros nunca saem do teu dispositivo. Zero uploads, zero servidores.',
  about_v2_title: 'Grátis para sempre', about_v2_text: 'Sem subscrição, sem limites de páginas, sem conta necessária.',
  about_v3_title: 'Instantâneo', about_v3_text: 'O processamento ocorre em tempo real no teu browser, sem esperas.',
  about_v4_title: 'Código aberto', about_v4_text: 'Código transparente e auditável, construído sobre bibliotecas open source reconhecidas.',
  about_tools_title: '25 ferramentas à tua disposição',
  about_tools_p: "O FusionPDF oferece uma suite completa para todas as tuas necessidades PDF diárias: juntar, dividir, comprimir, rodar, converter de Word ou Excel, assinar, marca d'água, numeração de páginas, e muito mais.",
  about_tools_link: 'Ver todas as ferramentas →',
  about_tech_title: 'Tecnologias utilizadas',
  about_bug_title: 'Encontraste um bug? Tens uma ideia?',
  about_bug_text: 'O FusionPDF é um projeto em constante evolução. O teu feedback ajuda-nos a melhorar.',
  about_bug_btn: 'Contacta-nos',
  faq_page_title: 'Perguntas frequentes',
  faq_page_sub: 'Tudo o que precisas saber sobre o FusionPDF',
  faq_q1: 'Os meus ficheiros estão seguros?',
  faq_a1: 'Sim, completamente. O FusionPDF processa os teus ficheiros <strong>diretamente no teu browser</strong>. Nenhum ficheiro é enviado para um servidor. Os teus documentos ficam no teu dispositivo em todo momento.',
  faq_q2: 'É realmente gratuito? Há limites?',
  faq_a2: 'Sim, completamente gratuito e sem limites. Sem plano premium, sem quotas de páginas, sem subscrição. Podes usar todas as ferramentas quantas vezes quiseres.',
  faq_q3: 'Que formatos de ficheiro são suportados?',
  faq_a3: 'O FusionPDF suporta os seguintes formatos:<ul style="margin-top:8px"><li><strong>PDF</strong> — todas as ferramentas PDF</li><li><strong>Imagens</strong> — JPG, PNG, WEBP</li><li><strong>Word</strong> — .docx</li><li><strong>Excel</strong> — .xlsx, .xls, .ods, .csv</li></ul>',
  faq_q4: 'Porque é que o serviço é gratuito?',
  faq_a4: 'O FusionPDF é um projeto open source para tornar as ferramentas PDF acessíveis a todos. Como o processamento ocorre no teu browser, os custos de infraestrutura são mínimos.',
  faq_q5: 'Posso usar o FusionPDF no telemóvel?',
  faq_a5: 'Sim, o FusionPDF é totalmente responsivo e funciona em smartphones e tablets. Algumas ferramentas intensivas podem ser mais lentas no telemóvel.',
  faq_q6: 'Qual é o tamanho máximo de ficheiro?',
  faq_a6: 'O FusionPDF não impõe nenhum limite. O limite real depende da memória disponível no teu browser. Para PDFs muito grandes, recomendamos usar um computador.',
  faq_q7: 'O site funciona sem ligação à internet?',
  faq_a7: 'É necessária ligação à internet no primeiro carregamento da página. Uma vez carregada, o processamento não requer mais ligação ativa.',
  faq_q8: 'Os PDFs protegidos por palavra-passe podem ser processados?',
  faq_a8: 'A maioria das ferramentas tenta abrir PDFs protegidos. A ferramenta <a href="unlock.html">Desbloquear PDF</a> permite-te remover a palavra-passe se a conheceres.',
  faq_q9: 'A qualidade do PDF é preservada?',
  faq_a9: 'Sim, para a maioria das operações a qualidade original é preservada a 100% pois as páginas são copiadas sem recodificação. Apenas a compressão reduz intencionalmente a qualidade.',
  faq_q10: 'Tenho um problema, o que devo fazer?',
  faq_a10: 'Primeiro tenta recarregar a página. Se o problema persistir, verifica que o teu browser está atualizado. Se o erro continuar, <a href="contact.html">contacta-nos</a> descrevendo o teu problema.',
"""

js = js.replace(
    "  il_drop1: 'Arrasta o 1º PDF aqui', il_drop2: 'Arrasta o 2º PDF aqui', il_success: 'PDF combinado.',\n  merge_title: 'Juntar PDF',",
    "  il_drop1: 'Arrasta o 1º PDF aqui', il_drop2: 'Arrasta o 2º PDF aqui', il_success: 'PDF combinado.'," + pt_add + "\n  merge_title: 'Juntar PDF',"
)

with open(r'C:\Documents\pdf-tools\js\lang.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("lang.js updated OK, size:", len(js))

# ===== 2. UPDATE HTML PAGES =====

# Helper: add data-t="back" to back links + lang notice banner to legal pages
def add_back_and_notice(html):
    # Fix back link (no data-t)
    html = html.replace(
        '<a href="index.html" class="back-link">← Tous les outils</a>',
        '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>'
    )
    # Add language notice banner after back link (only if not already present)
    if 'legal_lang_notice' not in html and 'class="legal-page"' in html:
        html = html.replace(
            '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>',
            '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>\n  <div style="background:#FFF7ED;border:1.5px solid #FED7AA;border-radius:10px;padding:12px 16px;margin:12px 0;font-size:.85rem;color:#92400E" data-t="legal_lang_notice">Cette page est uniquement disponible en français.</div>'
        )
    return html

# ---- mentions-legales.html ----
with open(r'C:\Documents\pdf-tools\mentions-legales.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = add_back_and_notice(html)
html = html.replace('<h1>Mentions légales</h1>', '<h1 data-t="legal_mentions_h1">Mentions légales</h1>')
with open(r'C:\Documents\pdf-tools\mentions-legales.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("mentions-legales.html updated")

# ---- politique-confidentialite.html ----
with open(r'C:\Documents\pdf-tools\politique-confidentialite.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = add_back_and_notice(html)
html = html.replace('<h1>Politique de confidentialité</h1>', '<h1 data-t="legal_privacy_h1">Politique de confidentialité</h1>')
with open(r'C:\Documents\pdf-tools\politique-confidentialite.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("politique-confidentialite.html updated")

# ---- cgu.html ----
with open(r'C:\Documents\pdf-tools\cgu.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = add_back_and_notice(html)
html = html.replace("<h1>Conditions générales d'utilisation</h1>", '<h1 data-t="legal_terms_h1">Conditions générales d\'utilisation</h1>')
with open(r'C:\Documents\pdf-tools\cgu.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("cgu.html updated")

# ---- a-propos.html ----
with open(r'C:\Documents\pdf-tools\a-propos.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = html.replace(
    '<a href="index.html" class="back-link">← Tous les outils</a>',
    '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>'
)
html = html.replace(
    '<p>Des outils PDF puissants, gratuits et 100% privés. Tout se passe dans votre navigateur — vos fichiers ne quittent jamais votre appareil.</p>',
    '<p data-t="about_hero_sub">Des outils PDF puissants, gratuits et 100% privés. Tout se passe dans votre navigateur — vos fichiers ne quittent jamais votre appareil.</p>'
)
html = html.replace(
    '<h2 style="font-size:1.2rem;font-weight:800;color:#1E293B;margin-bottom:4px">Notre mission</h2>',
    '<h2 style="font-size:1.2rem;font-weight:800;color:#1E293B;margin-bottom:4px" data-t="about_mission_title">Notre mission</h2>'
)
html = html.replace(
    "FusionPDF est né d'un constat simple : les meilleurs outils PDF en ligne sont soit payants, soit intrusifs, soit gourmands en données personnelles. Nous avons voulu créer une alternative : un service <strong>entièrement gratuit</strong>, <strong>sans inscription</strong>, <strong>sans publicité agressive</strong> et surtout <strong>sans aucun upload de vos fichiers</strong>.",
    '<span data-t="about_mission_p1" data-t-html>FusionPDF est né d\'un constat simple : les meilleurs outils PDF en ligne sont soit payants, soit intrusifs, soit gourmands en données personnelles. Nous avons voulu créer une alternative : un service <strong>entièrement gratuit</strong>, <strong>sans inscription</strong>, <strong>sans publicité agressive</strong> et surtout <strong>sans aucun upload de vos fichiers</strong>.</span>'
)
html = html.replace(
    'Tout le traitement se fait dans votre navigateur grâce aux technologies web modernes. Résultat : rapidité maximale, confidentialité totale, zéro friction.',
    '<span data-t="about_mission_p2">Tout le traitement se fait dans votre navigateur grâce aux technologies web modernes. Résultat : rapidité maximale, confidentialité totale, zéro friction.</span>'
)
# Value cards
html = html.replace('<h4>100% privé</h4>', '<h4 data-t="about_v1_title">100% privé</h4>')
html = html.replace('<p>Vos fichiers ne quittent jamais votre appareil. Zéro upload, zéro serveur.</p>', '<p data-t="about_v1_text">Vos fichiers ne quittent jamais votre appareil. Zéro upload, zéro serveur.</p>')
html = html.replace('<h4>Gratuit pour toujours</h4>', '<h4 data-t="about_v2_title">Gratuit pour toujours</h4>')
html = html.replace('<p>Aucun abonnement, aucune limite de pages, aucun compte requis.</p>', '<p data-t="about_v2_text">Aucun abonnement, aucune limite de pages, aucun compte requis.</p>')
html = html.replace('<h4>Instantané</h4>', '<h4 data-t="about_v3_title">Instantané</h4>')
html = html.replace("Le traitement s'effectue en temps réel dans votre navigateur, sans attente.", '<span data-t="about_v3_text">Le traitement s\'effectue en temps réel dans votre navigateur, sans attente.</span>')
html = html.replace('<h4>Open source</h4>', '<h4 data-t="about_v4_title">Open source</h4>')
html = html.replace('<p>Code transparent, auditable, construit sur des bibliothèques open source reconnues.</p>', '<p data-t="about_v4_text">Code transparent, auditable, construit sur des bibliothèques open source reconnues.</p>')
# Tools section
html = html.replace(
    '<h2 style="font-size:1.1rem;font-weight:800;color:#1E293B;margin-top:36px;margin-bottom:4px">22 outils à votre disposition</h2>',
    '<h2 style="font-size:1.1rem;font-weight:800;color:#1E293B;margin-top:36px;margin-bottom:4px" data-t="about_tools_title">25 outils à votre disposition</h2>'
)
html = html.replace(
    'FusionPDF propose une suite complète pour gérer tous vos besoins PDF quotidiens : fusion, division, compression, rotation, conversion depuis Word ou Excel, signature, filigrane, numérotation de pages, et bien plus.',
    '<span data-t="about_tools_p">FusionPDF propose une suite complète pour gérer tous vos besoins PDF quotidiens : fusion, division, compression, rotation, conversion depuis Word ou Excel, signature, filigrane, numérotation de pages, et bien plus.</span>'
)
html = html.replace(
    '<a href="index.html" style="color:#4F46E5;font-weight:700">Voir tous les outils →</a>',
    '<a href="index.html" style="color:#4F46E5;font-weight:700" data-t="about_tools_link">Voir tous les outils →</a>'
)
html = html.replace(
    '<h3>Technologies utilisées</h3>',
    '<h3 data-t="about_tech_title">Technologies utilisées</h3>'
)
html = html.replace(
    '<h3 style="font-size:1.05rem;font-weight:700;color:#4F46E5;margin-bottom:8px">Un bug ? Une idée ?</h3>',
    '<h3 style="font-size:1.05rem;font-weight:700;color:#4F46E5;margin-bottom:8px" data-t="about_bug_title">Un bug ? Une idée ?</h3>'
)
html = html.replace(
    "FusionPDF est un projet en constante évolution. Vos retours nous aident à l'améliorer.",
    '<span data-t="about_bug_text">FusionPDF est un projet en constante évolution. Vos retours nous aident à l\'améliorer.</span>'
)
html = html.replace(
    '>Nous contacter</a>',
    ' data-t="about_bug_btn">Nous contacter</a>',
    1  # only first occurrence (the CTA button)
)
with open(r'C:\Documents\pdf-tools\a-propos.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("a-propos.html updated")

# ---- faq.html ----
with open(r'C:\Documents\pdf-tools\faq.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = html.replace(
    '<a href="index.html" class="back-link">← Tous les outils</a>',
    '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>'
)
html = html.replace(
    '<h1 style="font-size:2rem;font-weight:800;margin-bottom:8px">Questions fréquentes</h1>',
    '<h1 style="font-size:2rem;font-weight:800;margin-bottom:8px" data-t="faq_page_title">Questions fréquentes</h1>'
)
html = html.replace(
    '<p style="color:#64748B;font-size:.95rem">Tout ce que vous devez savoir sur FusionPDF</p>',
    '<p style="color:#64748B;font-size:.95rem" data-t="faq_page_sub">Tout ce que vous devez savoir sur FusionPDF</p>'
)
# FAQ items - replace faq-q and faq-a content
faq_items = [
    ("Mes fichiers sont-ils en sécurité ?", "faq_q1"),
    ("C'est vraiment gratuit ? Il y a une limite ?", "faq_q2"),
    ("Quels formats de fichiers sont supportés ?", "faq_q3"),
    ("Pourquoi le service est-il gratuit ?", "faq_q4"),
    ("Puis-je utiliser FusionPDF sur mobile ?", "faq_q5"),
    ("Quelle est la taille maximale des fichiers ?", "faq_q6"),
    ("Le site fonctionne-t-il sans connexion internet ?", "faq_q7"),
    ("Mes PDF protégés par mot de passe peuvent-ils être traités ?", "faq_q8"),
    ("La qualité des PDF est-elle préservée ?", "faq_q9"),
    ("Je rencontre un problème, que faire ?", "faq_q10"),
]
for q_text, q_key in faq_items:
    html = html.replace(
        f'<div class="faq-q">{q_text}</div>',
        f'<div class="faq-q" data-t="{q_key}">{q_text}</div>'
    )

# For faq-a blocks, add data-t-html attributes
faq_answers = [
    ('Oui, totalement. FusionPDF traite vos fichiers', 'faq_a1'),
    ("Oui, entièrement gratuit et sans limite. Pas de plan premium", 'faq_a2'),
    ('FusionPDF supporte les formats suivants selon les outils', 'faq_a3'),
    ("FusionPDF est un projet open source développé pour rendre", 'faq_a4'),
    ('Oui, FusionPDF est entièrement responsive et fonctionne sur smartphone', 'faq_a5'),
    ("Il n'y a pas de limite imposée par FusionPDF", 'faq_a6'),
    ('Une connexion internet est nécessaire au premier chargement', 'faq_a7'),
    ("La plupart des outils tentent d'ouvrir les PDF protégés en ignorant les restrictions", 'faq_a8'),
    ('Oui, pour la plupart des opérations (fusion, division, rotation,', 'faq_a9'),
    ("Essayez d'abord de recharger la page. Si le problème persiste,", 'faq_a10'),
]
for a_start, a_key in faq_answers:
    # Find and replace <div class="faq-a"> that starts with this text
    html = re.sub(
        r'<div class="faq-a">(' + re.escape(a_start) + r')',
        f'<div class="faq-a" data-t="{a_key}" data-t-html>\\1',
        html
    )

with open(r'C:\Documents\pdf-tools\faq.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("faq.html updated")

# ---- contact.html ----
with open(r'C:\Documents\pdf-tools\contact.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = html.replace(
    '<a href="index.html" class="back-link">← Tous les outils</a>',
    '<a href="index.html" class="back-link" data-t="back">← Tous les outils</a>'
)
html = html.replace(
    '<h1 style="font-size:2rem;font-weight:800;margin-bottom:8px">Nous contacter</h1>',
    '<h1 style="font-size:2rem;font-weight:800;margin-bottom:8px" data-t="contact_title">Nous contacter</h1>'
)
html = html.replace(
    "Une question, un bug, une suggestion ? On vous répond généralement sous 48h.",
    '<span data-t="contact_sub">Une question, un bug, une suggestion ? On vous répond généralement sous 48h.</span>'
)
html = html.replace(
    '<h3 style="font-size:1.05rem;font-weight:700;margin-bottom:20px;color:#1E293B">Envoyer un message</h3>',
    '<h3 style="font-size:1.05rem;font-weight:700;margin-bottom:20px;color:#1E293B" data-t="contact_form_title">Envoyer un message</h3>'
)
html = html.replace('<label for="name">Nom</label>', '<label for="name" data-t="contact_name">Nom</label>')
html = html.replace('placeholder="Votre nom"', 'placeholder="Votre nom" data-t="contact_name_ph"')
html = html.replace('<label for="email">Adresse e-mail</label>', '<label for="email" data-t="contact_email_label">Adresse e-mail</label>')
html = html.replace('placeholder="votre@email.com"', 'placeholder="votre@email.com" data-t="contact_email_ph"')
html = html.replace('<label for="subject">Sujet</label>', '<label for="subject" data-t="contact_subject_label">Sujet</label>')
html = html.replace('<option value="bug">Signaler un bug</option>', '<option value="bug" data-t="contact_subj_bug">Signaler un bug</option>')
html = html.replace("<option value=\"suggestion\">Suggestion / idée d'outil</option>", '<option value="suggestion" data-t="contact_subj_idea">Suggestion / idée d\'outil</option>')
html = html.replace('<option value="question">Question générale</option>', '<option value="question" data-t="contact_subj_q">Question générale</option>')
html = html.replace('<option value="legal">Question légale / RGPD</option>', '<option value="legal" data-t="contact_subj_legal">Question légale / RGPD</option>')
html = html.replace('<option value="other">Autre</option>', '<option value="other" data-t="contact_subj_other">Autre</option>')
html = html.replace('<label for="message">Message</label>', '<label for="message" data-t="contact_msg_label">Message</label>')
html = html.replace('placeholder="Décrivez votre demande en détail…"', 'placeholder="Décrivez votre demande en détail…" data-t="contact_msg_ph"')
html = html.replace('>Envoyer le message</button>', ' data-t="contact_send_btn">Envoyer le message</button>')
html = html.replace(
    '<p style="color:#166534;font-weight:700">Message envoyé !</p>',
    '<p style="color:#166534;font-weight:700" data-t="contact_sent_msg">Message envoyé !</p>'
)
html = html.replace(
    '<h3 style="font-size:.9rem;font-weight:700;color:#1E293B;margin-bottom:10px">Avant de nous contacter</h3>',
    '<h3 style="font-size:.9rem;font-weight:700;color:#1E293B;margin-bottom:10px" data-t="contact_hint_title">Avant de nous contacter</h3>'
)
html = html.replace(
    'Consultez d\'abord notre <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — votre question y est peut-être déjà répondue. Pour les bugs, précisez votre navigateur et système d\'exploitation.',
    '<span data-t="contact_hint_p" data-t-html>Consultez d\'abord notre <a href="faq.html" style="color:#4F46E5;font-weight:600">FAQ</a> — votre question y est peut-être déjà répondue. Pour les bugs, précisez votre navigateur et système d\'exploitation.</span>'
)
with open(r'C:\Documents\pdf-tools\contact.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("contact.html updated")

print("\nAll static pages updated successfully!")
