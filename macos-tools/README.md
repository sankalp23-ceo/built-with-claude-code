# macOS-native tools

Small Swift command-line tools that do on a Mac what usually needs ffmpeg, Whisper,
Tesseract or a cloud API. Each one is a single file that calls Apple's own frameworks
(Vision, Speech, PDFKit, AVFoundation), so nothing has to be installed beyond the Xcode
command-line tools, and no file leaves the machine.

| Tool | What it does |
|---|---|
| [ocr-vision](ocr-vision) | OCR for scanned PDFs and images with Apple Vision |
| [transcribe-speech](transcribe-speech) | On-device speech-to-text with timestamps (SpeechAnalyzer) |
| [video-frames](video-frames) | Pulls only the frames where the picture changes, e.g. each new slide in a lecture video |
| [pdf-render-pages](pdf-render-pages) | Renders every PDF page to PNG at any DPI |
| [contact-sheet](contact-sheet) | Tiles many images into one labelled JPEG for a quick look |
| [slides-to-video](slides-to-video) | Slide deck + script → narrated MP4 with the Mac's own voice |

Build any of them with:

```bash
swiftc -O tool.swift -o tool                    # or, for files with @main:
swiftc -O -parse-as-library tool.swift -o tool
```
