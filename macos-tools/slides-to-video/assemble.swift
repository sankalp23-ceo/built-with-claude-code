// Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
// Assemble slides + voiceover into an MP4.
// Usage: assemble timeline.json out.mp4
// timeline.json: [{png, aiff, speech, hold}] -- each slide image is held for `hold` seconds and its
// voice clip starts when the image appears. Images cross-fade over FADE seconds.
import AVFoundation
import CoreGraphics
import ImageIO
import Foundation

struct Seg: Decodable { let png: String; let aiff: String; let speech: Double; let hold: Double }

@main struct Assemble {
  static func main() async throws {
    let args = CommandLine.arguments
    let segs = try JSONDecoder().decode([Seg].self, from: Data(contentsOf: URL(fileURLWithPath: args[1])))
    let out = URL(fileURLWithPath: args[2])
    let W = 1920, H = 1080, FPS: Int32 = 30, LEAD = 0.4, TAIL = 0.6, FADE = 0.3

    func load(_ p: String) -> CGImage {
      let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: p) as CFURL, nil)!
      return CGImageSourceCreateImageAtIndex(src, 0, nil)!
    }
    let imgs = segs.map { load($0.png) }
    var starts: [Double] = []; var t = LEAD
    for s in segs { starts.append(t); t += s.hold }
    let total = t + TAIL
    let nFrames = Int((total * Double(FPS)).rounded(.up))

    // 1. Silent video
    let tmp = FileManager.default.temporaryDirectory.appendingPathComponent("assemble_video.mov")
    try? FileManager.default.removeItem(at: tmp)
    let writer = try AVAssetWriter(outputURL: tmp, fileType: .mov)
    let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
      AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: W, AVVideoHeightKey: H,
      AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 6_000_000]])
    input.expectsMediaDataInRealTime = false
    let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
      kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA,
      kCVPixelBufferWidthKey as String: W, kCVPixelBufferHeightKey as String: H])
    writer.add(input)
    writer.startWriting(); writer.startSession(atSourceTime: .zero)
    let space = CGColorSpace(name: CGColorSpace.sRGB)!
    let rect = CGRect(x: 0, y: 0, width: W, height: H)
    for f in 0..<nFrames {
      let time = Double(f) / Double(FPS)
      var j = 0
      for (i, s) in starts.enumerated() where time >= s { j = i }
      while !input.isReadyForMoreMediaData { Thread.sleep(forTimeInterval: 0.002) }
      var pb: CVPixelBuffer?
      CVPixelBufferPoolCreatePixelBuffer(nil, adaptor.pixelBufferPool!, &pb)
      guard let buf = pb else { fatalError("no pixel buffer") }
      CVPixelBufferLockBaseAddress(buf, [])
      let ctx = CGContext(data: CVPixelBufferGetBaseAddress(buf), width: W, height: H, bitsPerComponent: 8,
                          bytesPerRow: CVPixelBufferGetBytesPerRow(buf), space: space,
                          bitmapInfo: CGImageAlphaInfo.premultipliedFirst.rawValue | CGBitmapInfo.byteOrder32Little.rawValue)!
      let into = time - starts[j]
      if j > 0 && into < FADE {
        ctx.draw(imgs[j - 1], in: rect)
        ctx.setAlpha(CGFloat(into / FADE))
      }
      ctx.draw(imgs[j], in: rect)
      CVPixelBufferUnlockBaseAddress(buf, [])
      adaptor.append(buf, withPresentationTime: CMTime(value: CMTimeValue(f), timescale: FPS))
    }
    input.markAsFinished()
    await writer.finishWriting()
    if writer.status != .completed { fatalError("video write failed: \(String(describing: writer.error))") }

    // 2. Add the voice clips at each slide's start time
    let comp = AVMutableComposition()
    let vAsset = AVURLAsset(url: tmp)
    let vTrack = try await vAsset.loadTracks(withMediaType: .video).first!
    let vDur = try await vAsset.load(.duration)
    let cv = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
    try cv.insertTimeRange(CMTimeRange(start: .zero, duration: vDur), of: vTrack, at: .zero)
    let ca = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
    for (i, s) in segs.enumerated() where !s.aiff.isEmpty {
      let a = AVURLAsset(url: URL(fileURLWithPath: s.aiff))
      let at = try await a.loadTracks(withMediaType: .audio).first!
      let d = try await a.load(.duration)
      try ca.insertTimeRange(CMTimeRange(start: .zero, duration: d), of: at,
                             at: CMTime(seconds: starts[i], preferredTimescale: 600))
    }
    try? FileManager.default.removeItem(at: out)
    guard let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetHighestQuality) else { fatalError("no export session") }
    try await ex.export(to: out, as: .mp4)
    print(String(format: "done: %.1f s, %d frames", total, nFrames))
  }
}
