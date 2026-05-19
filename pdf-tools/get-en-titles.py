import re

with open('js/lang.js', 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
start = next(i for i, l in enumerate(lines) if '  en: {' in l)
# find closing brace of en block
depth = 0
end = start
for i, l in enumerate(lines[start:], start):
    depth += l.count('{') - l.count('}')
    if depth <= 0 and i > start:
        end = i
        break

en_block = '\n'.join(lines[start:end+1])

pattern = re.compile(r"([a-zA-Z0-9_]+):\s*'((?:[^'\\]|\\.)*?)'")
en = {k: v for k, v in pattern.findall(en_block)}

title_keys = [
    'split_title', 'compress_title', 'rotate_title', 'wm_title', 'crop_title',
    'resize_title', 'protect_title', 'unlock_title', 'sign_title', 'pdf2img_title',
    'img2pdf_title', 'word2pdf_title', 'excel2pdf_title', 'html2pdf_title',
    'extxt_title', 'scan_title', 'repair_title', 'pdfa_title', 'gray_title',
    'dp_title', 'dup_title', 'hf_title', 'il_title', 'pn_title', 'meta_title',
    'reorder_title', 'reverse_title',
]
for k in title_keys:
    print(f'{k}: {en.get(k, "NOT FOUND")}')
