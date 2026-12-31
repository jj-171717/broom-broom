"""Tile renders into one contact sheet: sheet.py OUTPUT COLUMNS IMAGE..."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def sheet(output, columns, paths, width=480):
    tiles = [Image.open(path).convert("RGB") for path in paths]
    height = round(width * tiles[0].height / tiles[0].width)
    rows = (len(tiles) + columns - 1) // columns
    page = Image.new("RGB", (width * columns, height * rows), "black")
    for index, (tile, path) in enumerate(zip(tiles, paths)):
        place = (index % columns * width, index // columns * height)
        page.paste(tile.resize((width, height), Image.LANCZOS), place)
        ImageDraw.Draw(page).text((place[0] + 6, place[1] + 4), Path(path).stem, fill="white")
    page.save(output)


if __name__ == "__main__":
    sheet(sys.argv[1], int(sys.argv[2]), sys.argv[3:])
