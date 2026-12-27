#!/usr/bin/env python3
"""Make light WebP copies of the page photos and point srcset at them.

Run from the repository root after adding or replacing a photo:
    python3 tools/fotos-livianas.py
The originals stay untouched: the photo viewer and big screens still use them.
Needs Pillow (dev only). Safe to run again; it rewrites its own attributes.
"""
import math
import os
import re
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageOps

OUT = 'assets/images/m'
QUALITY = 84
SMALL = [480, 720]
# container class -> (widths, sizes); the first container found above the <img> wins
GROUPS = [
    ('unit-photos', [480], '160px'),
    ('terrace-moments', SMALL, '(max-width: 600px) 45vw, 350px'),
    ('gallery-grid', SMALL, '(max-width: 600px) 45vw, 350px'),
    ('why-layout', [720, 1000], '(max-width: 900px) 90vw, 530px'),
    ('tour-banner', [720], '(max-width: 600px) 90vw, 580px'),
    ('event-card', [720, 1000], '(max-width: 600px) 75vw, 600px'),
]
BY_CLASS = {'hero-badge': ([480], '190px'), 'location-image': (SMALL, '(max-width: 600px) 90vw, 420px')}


def make(job):
    source, width, target = job
    with Image.open(source) as im:
        icc = im.info.get('icc_profile')
        im = ImageOps.exif_transpose(im).convert('RGB')
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(target, 'WEBP', quality=QUALITY, method=6, icc_profile=icc)


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = {}
    for page, prefix in (('index.html', ''), ('en/index.html', '../')):
        html = open(page, encoding='utf-8').read()

        def light(match):
            tag = re.sub(r' (srcset|sizes)="[^"]*"', '', match.group(0))
            src = re.search(r' src="([^"]+)"', tag)
            if not src or 'assets/images/' not in src.group(1):
                return tag
            path, _, version = src.group(1).removeprefix(prefix).partition('?')
            name = re.search(r'class="([^"]*)"', tag)
            rule = next((r for c, r in BY_CLASS.items() if name and c in name.group(1)), None)
            if not rule:
                before = html[:match.start()]
                found = [(before.rfind(f'class="{c}'), w, s) for c, w, s in GROUPS]
                found += [(m.start(), w, s) for c, w, s in GROUPS for m in re.finditer(rf'class="[^"]*\b{c}\b', before)]
                position, widths, sizes = max(found)
                if position < 0:
                    return tag
                rule = widths, sizes
            with Image.open(path) as im:
                upright = ImageOps.exif_transpose(im)
                full = upright.width
                # Frames are about 4:3 and crop wider photos, which then need more pixels
                wide = max(1, upright.width / upright.height * 3 / 4)
            query = f'?{version}' if version else ''
            stem = os.path.splitext(os.path.basename(path))[0] + ('-jpeg' if path.endswith('.jpeg') else '')
            options = []
            for width in rule[0]:
                if width > full * 0.92:
                    continue
                target = f'{OUT}/{stem}-{width}.webp'
                jobs[target] = (path, width, target)
                options.append(f'{prefix}{target}{query} {width}w')
            if not options:
                return tag
            options.append(f'{src.group(1)} {full}w')
            sizes = re.sub(r'(\d+)(vw|px)(?!\))', lambda m: f'{math.ceil(int(m[1]) * wide - 0.01)}{m[2]}', rule[1])
            extra = f' srcset="{", ".join(options)}" sizes="{sizes}"'
            return tag[:src.end()] + extra + tag[src.end():]

        new = re.sub(r'<img\b[^>]*>', light, html)
        open(page, 'w', encoding='utf-8').write(new)
    for old in os.listdir(OUT):
        if f'{OUT}/{old}' not in jobs:
            os.remove(f'{OUT}/{old}')
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(make, jobs.values()))
    print(len(jobs), 'light photos,', sum(os.path.getsize(t) for t in jobs) // 1024, 'KB')


if __name__ == '__main__':
    main()
