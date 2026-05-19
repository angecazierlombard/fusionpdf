"""Add missing hreflang alternate tags (fr, de, es, pt, it) to all HTML pages."""
import os, re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
langs = ['fr', 'de', 'es', 'pt', 'it']

patched = 0
skipped = []

for fname in sorted(html_files):
    content = open(fname, encoding='utf-8').read()

    # Find the x-default hreflang line to use as anchor
    m = re.search(r'(<link rel="alternate" hreflang="x-default" href="([^"]+)"[^>]*>)', content)
    if not m:
        skipped.append(f'{fname}: no x-default hreflang anchor')
        continue

    anchor_tag = m.group(1)
    page_url = m.group(2)

    # Check if already has fr hreflang (already patched)
    if 'hreflang="fr"' in content:
        continue

    # Build the new hreflang tags
    new_tags = '\n'.join(
        f'  <link rel="alternate" hreflang="{lang}" href="{page_url}">'
        for lang in langs
    )

    # Insert after the x-default line
    new_content = content.replace(
        anchor_tag,
        anchor_tag + '\n' + new_tags,
        1
    )

    if new_content == content:
        skipped.append(f'{fname}: replacement had no effect')
        continue

    open(fname, 'w', encoding='utf-8').write(new_content)
    patched += 1
    print(f'Patched: {fname}')

print(f'\nDone: {patched} patched, {len(skipped)} skipped/issues')
for s in skipped:
    print(f'  {s}')
