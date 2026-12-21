// Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import Foundation
import Vision
import AppKit
// usage: ocr <image paths...>  -> prints text per image separated by markers
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("### FAIL \(path)"); continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = true
    let h = VNImageRequestHandler(cgImage: cg, options: [:])
    try? h.perform([req])
    print("### PAGE \(path)")
    for o in (req.results ?? []) { if let c = o.topCandidates(1).first { print(c.string) } }
}
