// Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import Speech
import AVFoundation
import Foundation

@main struct Transcribe {
  static func main() async throws {
    let path = CommandLine.arguments[1]
    let locale = Locale(identifier: CommandLine.arguments.count > 2 ? CommandLine.arguments[2] : "en-IN")
    let transcriber = SpeechTranscriber(locale: locale, transcriptionOptions: [], reportingOptions: [], attributeOptions: [.audioTimeRange])
    let analyzer = SpeechAnalyzer(modules: [transcriber])
    let file = try AVAudioFile(forReading: URL(fileURLWithPath: path))
    FileHandle.standardError.write("file ok: \(file.length) frames @ \(file.fileFormat.sampleRate)\n".data(using: .utf8)!)
    let collector = Task {
      for try await r in transcriber.results {
        let start = r.range.start.seconds
        let txt = String(r.text.characters)
        let t = start.isFinite ? Int(start) : -1
        print(String(format: "[%02d:%02d] ", t / 60, t % 60) + txt)
        fflush(stdout)
      }
    }
    if let last = try await analyzer.analyzeSequence(from: file) {
      try await analyzer.finalizeAndFinish(through: last)
    } else {
      await analyzer.cancelAndFinishNow()
    }
    try await collector.value
    FileHandle.standardError.write("done\n".data(using: .utf8)!)
  }
}
