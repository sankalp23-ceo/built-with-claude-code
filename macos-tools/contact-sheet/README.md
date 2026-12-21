# contact-sheet

Tiles any number of images into one JPEG grid, with each file name printed above its tile.
Useful for checking dozens of extracted frames or rendered pages in a single look, or for
showing them to Claude in one image instead of forty.

```bash
swiftc -O contact_sheet.swift -o sheet
./sheet sheet.jpg 5 384 out/*.jpg      # output, columns, tile width in px, images
```

Tiles are 16:9.
