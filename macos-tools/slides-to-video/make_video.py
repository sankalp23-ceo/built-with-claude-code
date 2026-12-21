"""Turn a slide deck and a narration script into a narrated MP4, with nothing but macOS.

No ffmpeg, no cloud text-to-speech. Slides are rendered with PDFKit, the voice is the Mac's
own `say`, and AVFoundation (assemble.swift) lays the pictures and voice clips on one timeline
with cross-fades.

Usage:
    python3 make_video.py slides.pdf script.json out.mp4 [--voice Daniel] [--rate 180]

slides.pdf   the deck exported to PDF (PowerPoint, Keynote or Google Slides all work)
script.json  a list of [page, narration] or [page, narration, how_to_say_it]
             page is the 1-based PDF page. Several lines can share a page: the slide holds
             while each line is read. An empty narration holds the page for 2 seconds in silence.
             The optional third item is what the voice reads, for words the voice says badly
             (e.g. "SEBI" -> "Say-bee").

Needs the Xcode command-line tools (swiftc). See example_script.json.

Author: Sankalp Dharana. Built with Claude Code, December 2026.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RENDER_SRC = os.path.join(HERE, '..', 'pdf-render-pages', 'pdf_render_pages.swift')

def arg(flag, default):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default

pos = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith('--') and not sys.argv[i - 1].startswith('--')]
if len(pos) != 3:
    sys.exit(__doc__)
PDF, SCRIPT, OUT = (os.path.abspath(p) for p in pos)
VOICE, RATE = arg('--voice', 'Daniel'), arg('--rate', '180')
SEGMENTS = [tuple(s) for s in json.load(open(SCRIPT, encoding='utf-8'))]
BUILD = tempfile.mkdtemp(prefix='slides2video-')

# 1. render every page of the deck to PNG (144 dpi: a 13.33 in wide slide -> 1920 px)
render = os.path.join(BUILD, 'pdfrender')
subprocess.run(['swiftc', '-O', RENDER_SRC, '-o', render], check=True)
subprocess.run([render, PDF, os.path.join(BUILD, 'page'), '144'], check=True)
pages = sorted(f for f in os.listdir(BUILD) if f.startswith('page') and f.endswith('.png'))

# 2. one voice clip per line, timed with afinfo
timeline = []
for i, seg in enumerate(SEGMENTS, start=1):
    page, text = seg[0], seg[1]
    speak = seg[2] if len(seg) > 2 else text
    png, aiff = os.path.join(BUILD, pages[page - 1]), os.path.join(BUILD, f'{i:02d}.aiff')
    if text:
        subprocess.run(['say', '-v', VOICE, '-r', str(RATE), '-o', aiff, speak], check=True)
        info = subprocess.run(['afinfo', aiff], capture_output=True, text=True).stdout
        dur = float(re.search(r'estimated duration: ([\d.]+)', info).group(1))
    else:
        aiff, dur = '', 2.0
    new_slide = i == len(SEGMENTS) or SEGMENTS[i][0] != page
    # a longer pause before the picture changes than between lines on the same slide
    timeline.append({'png': png, 'aiff': aiff, 'speech': dur, 'hold': dur + (0.7 if new_slide else 0.25)})
    print(f'{i:02d} page {page}  {dur:5.2f}s')

json.dump(timeline, open(os.path.join(BUILD, 'timeline.json'), 'w'), indent=1)
print(f'total {sum(t["hold"] for t in timeline) + 0.4:.1f}s')

# 3. assemble with AVFoundation
exe = os.path.join(BUILD, 'assemble')
subprocess.run(['swiftc', '-O', '-parse-as-library', os.path.join(HERE, 'assemble.swift'), '-o', exe], check=True)
subprocess.run([exe, os.path.join(BUILD, 'timeline.json'), OUT], check=True)
print('wrote', OUT)
