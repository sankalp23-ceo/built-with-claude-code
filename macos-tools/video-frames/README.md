# video-frames

Pulls the frames of a video where the picture actually changes, and skips the rest. Good for
turning a recorded lecture or a screen recording into one image per slide.

```bash
swiftc -O -parse-as-library video_frames.swift -o frames
mkdir out && ./frames lecture.mp4 out 2 6
#                     video     dir step-seconds diff-threshold
```

Every `step` seconds it grabs a frame, shrinks it to a 64×36 grey thumbnail and compares it
with the last frame it kept. If the mean pixel difference is above the threshold, the frame
is saved as `f_<seconds>_<mm>-<ss>.jpg`. A threshold of 4–8 works for slides.

Pair it with [contact-sheet](../contact-sheet) to see everything at once, and with
[ocr-vision](../ocr-vision) to read the slides.
