# slides-to-video

Turns a slide deck and a narration script into a narrated MP4 using only macOS: PDFKit
renders the slides, the built-in `say` voice reads the script, and AVFoundation
(`assemble.swift`) lays pictures and voice on one timeline with cross-fades.

```bash
python3 make_video.py slides.pdf example_script.json out.mp4 --voice Daniel --rate 180
```

`script.json` is a list of `[page, narration]` or `[page, narration, how_to_say_it]`:

- several lines can share one page, so a slide stays up while each line is read;
- an empty narration holds the page for two seconds in silence (a closing slide);
- the optional third item is what the voice actually says, for words it gets wrong.

The script times each clip with `afinfo`, leaves a slightly longer pause before the picture
changes than between lines on the same slide, and builds the video at 30 fps.

`assemble.swift` can also be used on its own:
`assemble timeline.json out.mp4`, where `timeline.json` is
`[{"png": ..., "aiff": ..., "speech": seconds, "hold": seconds}, ...]`.

Needs Python 3 and the Xcode command-line tools.
