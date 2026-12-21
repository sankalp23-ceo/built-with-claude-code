# ocr-vision

OCR with Apple's Vision framework. Prints the recognised text of each image, page by page.

Many Indian law-report PDFs (SCC prints, for example) are images with no text layer, so
copy-paste and search do not work. This reads them on-device, with no Tesseract and no upload.

```bash
swiftc -O ocr_vision.swift -o ocr
./ocr page_p01.png page_p02.png > judgment.txt
```

For a scanned PDF, first turn its pages into images with [pdf-render-pages](../pdf-render-pages):

```bash
./pdfrender judgment.pdf page 200 && ./ocr page_p*.png > judgment.txt
```

Output: `### PAGE <file>` followed by that page's lines. Uses the accurate recognition level
with language correction on.
