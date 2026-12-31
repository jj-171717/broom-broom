"""Put reference, render and outline overlay side by side: compare.py REFERENCE RENDER OUTPUT"""
import sys

from PIL import Image, ImageFilter


def compare(reference_path, render_path, output):
    reference = Image.open(reference_path).convert("RGBA")
    render = Image.open(render_path).convert("RGBA").resize(reference.size, Image.LANCZOS)
    pasted = Image.alpha_composite(reference, render)
    edge = render.split()[3].filter(ImageFilter.FIND_EDGES).point(lambda value: 255 if value > 40 else 0)
    overlay = reference.copy()
    overlay.paste((255, 0, 200, 255), mask=edge.filter(ImageFilter.MaxFilter(3)))
    page = Image.new("RGB", (reference.width * 3, reference.height))
    for index, tile in enumerate((reference, pasted, overlay)):
        page.paste(tile.convert("RGB"), (index * reference.width, 0))
    page.crop((0, int(page.height * 0.45), page.width, int(page.height * 0.9))).save(output)


if __name__ == "__main__":
    compare(*sys.argv[1:4])
