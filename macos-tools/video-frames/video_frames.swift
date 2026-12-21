// Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import AVFoundation
import AppKit
import CoreGraphics

// usage: frames <video> <outdir> <stepSeconds> <diffThreshold>
func thumb(_ img: CGImage) -> [UInt8] {
  let w = 64, h = 36
  var px = [UInt8](repeating: 0, count: w*h)
  let cs = CGColorSpaceCreateDeviceGray()
  let ctx = CGContext(data: &px, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w, space: cs, bitmapInfo: CGImageAlphaInfo.none.rawValue)!
  ctx.interpolationQuality = .medium
  ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
  return px
}
func diff(_ a: [UInt8], _ b: [UInt8]) -> Double {
  var s = 0; for i in 0..<a.count { s += abs(Int(a[i]) - Int(b[i])) }
  return Double(s) / Double(a.count)
}
@main struct F {
  static func main() async throws {
    let a = CommandLine.arguments
    let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
    let dur = try await asset.load(.duration).seconds
    let step = Double(a[3])!, thr = Double(a[4])!
    let gen = AVAssetImageGenerator(asset: asset)
    gen.appliesPreferredTrackTransform = true
    gen.maximumSize = CGSize(width: 1920, height: 1080)
    gen.requestedTimeToleranceBefore = CMTime(seconds: 0.5, preferredTimescale: 600)
    gen.requestedTimeToleranceAfter = CMTime(seconds: 0.5, preferredTimescale: 600)
    var last: [UInt8]? = nil
    var t = 1.0, kept = 0
    while t < dur {
      let (img, _) = try await gen.image(at: CMTime(seconds: t, preferredTimescale: 600))
      let th = thumb(img)
      let d = last == nil ? 999 : diff(th, last!)
      if d > thr {
        let rep = NSBitmapImageRep(cgImage: img)
        let name = String(format: "%@/f_%05d_%02d-%02d.jpg", a[2], Int(t), Int(t)/60, Int(t)%60)
        try rep.representation(using: .jpeg, properties: [.compressionFactor: 0.8])!.write(to: URL(fileURLWithPath: name))
        print(String(format: "keep t=%5.0f (%02d:%02d) diff=%.1f", t, Int(t)/60, Int(t)%60, d))
        last = th; kept += 1
      }
      t += step
    }
    print("kept", kept, "duration", dur)
  }
}
