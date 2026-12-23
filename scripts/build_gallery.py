#!/usr/bin/env python3
"""Prepare the photo gallery.

Put photos (JPG, PNG, WEBP or iPhone HEIC) in images/gallery/ and run this script
(GitHub runs it automatically, see .github/workflows/gallery.yml). It writes:

  images/gallery/web/<name>.jpg     max 1600 px, for the full-screen view
  images/gallery/thumbs/<name>.jpg  max 600 px, for the grid
  images/gallery/gallery.json       the list the website reads

Photos are shown in file-name order, so name them 01-..., 02-... to choose the order.
Deleting a photo from images/gallery/ removes it from the website too.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'images' / 'gallery'
WEB, THUMB = SRC / 'web', SRC / 'thumbs'
EXTS = {'.jpg', '.jpeg', '.png', '.webp', '.heic', '.heif'}
SIZES = {WEB: 1600, THUMB: 600}


def main():
    WEB.mkdir(parents=True, exist_ok=True)
    THUMB.mkdir(parents=True, exist_ok=True)
    photos = sorted((p for p in SRC.iterdir() if p.is_file() and p.suffix.lower() in EXTS), key=lambda p: p.name.lower())
    items, keep = [], set()
    for src in photos:
        name = src.stem + '.jpg'
        keep.add(name)
        try:
            with Image.open(src) as im:
                im = ImageOps.exif_transpose(im).convert('RGB')     # fix phone rotation
                w, h = im.size
                for folder, size in SIZES.items():
                    out = folder / name
                    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
                        continue                                       # already up to date
                    copy = im.copy()
                    copy.thumbnail((size, size), Image.LANCZOS)
                    copy.save(out, 'JPEG', quality=82 if folder is WEB else 78, optimize=True, progressive=True)
                ww, hh = Image.open(WEB / name).size
        except Exception as err:                                       # skip unreadable files, keep going
            print(f'skipped {src.name}: {err}', file=sys.stderr)
            keep.discard(name)
            continue
        items.append({'src': f'images/gallery/web/{name}', 'thumb': f'images/gallery/thumbs/{name}', 'w': ww, 'h': hh})
        print(f'ok {src.name} ({w}x{h})')
    for folder in SIZES:                                               # remove photos deleted from the folder
        for old in folder.glob('*.jpg'):
            if old.name not in keep:
                old.unlink()
                print(f'removed {folder.name}/{old.name}')
    (SRC / 'gallery.json').write_text(json.dumps(items, indent=2) + '\n', encoding='utf-8')
    print(f'{len(items)} photo(s) in gallery.json')


if __name__ == '__main__':
    main()
