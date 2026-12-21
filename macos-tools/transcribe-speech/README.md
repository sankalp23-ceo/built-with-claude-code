# transcribe-speech

On-device speech-to-text with Apple's `SpeechAnalyzer` / `SpeechTranscriber`. Prints one
line per phrase with an `[mm:ss]` timestamp. No Whisper, no API key, nothing uploaded.

```bash
swiftc -O -parse-as-library transcribe_speech.swift -o transcribe
./transcribe recording.m4a          # locale defaults to en-IN
./transcribe recording.m4a en-GB
```

Needs macOS 26 or later (the `SpeechAnalyzer` API). The first run for a locale may download
Apple's speech model for it.
