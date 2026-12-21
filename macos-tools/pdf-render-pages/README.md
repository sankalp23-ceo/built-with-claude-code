# pdf-render-pages

Renders every page of a PDF to a PNG with PDFKit, on a white background, at any DPI.

```bash
swiftc -O pdf_render_pages.swift -o pdfrender
./pdfrender deck.pdf page 144      # -> page_p01.png, page_p02.png, ...
```

144 DPI turns a 13.33-inch-wide slide into a 1920-pixel-wide image. Used by
[ocr-vision](../ocr-vision) for scanned judgments and by [slides-to-video](../slides-to-video).
