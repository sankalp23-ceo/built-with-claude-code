// Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import AppKit
// usage: sheet <out.jpg> <cols> <tileW> <imgs...>
let a = CommandLine.arguments
let out = a[1], cols = Int(a[2])!, tw = CGFloat(Double(a[3])!)
let files = Array(a.dropFirst(4))
let th = tw * 9 / 16 + 22
let rows = (files.count + cols - 1) / cols
let W = Int(tw) * cols, H = Int(th) * rows
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
NSColor.white.setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
for (i, f) in files.enumerated() {
  let r = i / cols, c = i % cols
  let x = CGFloat(c) * tw, y = CGFloat(H) - CGFloat(r + 1) * th
  if let img = NSImage(contentsOfFile: f) { img.draw(in: NSRect(x: x + 2, y: y + 2, width: tw - 4, height: tw * 9 / 16 - 4)) }
  let label = (f as NSString).lastPathComponent
  (label as NSString).draw(at: NSPoint(x: x + 4, y: y + tw * 9 / 16 + 2), withAttributes: [.font: NSFont.boldSystemFont(ofSize: 14), .foregroundColor: NSColor.red])
}
NSGraphicsContext.restoreGraphicsState()
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.75])!.write(to: URL(fileURLWithPath: out))
