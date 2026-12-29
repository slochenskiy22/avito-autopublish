import sys
from pathlib import Path
from PIL import Image
from rembg import remove

def process(src, dst):
    img = Image.open(src).convert('RGBA')
    cut = remove(img)
    bbox = cut.getbbox()
    if bbox:
        cut = cut.crop(bbox)
    side = int(max(cut.size) * 1.2)
    bg = Image.new('RGB', (side, side), (245, 245, 245))
    bg.paste(cut, ((side - cut.width) // 2, (side - cut.height) // 2), cut)
    bg = bg.resize((1600, 1600))
    bg.save(dst, quality=92)

if __name__ == '__main__':
    Path('images').mkdir(exist_ok=True)
    for f in Path('inbox').glob('*.*'):
        process(f, Path('images') / (f.stem + '.jpg'))
