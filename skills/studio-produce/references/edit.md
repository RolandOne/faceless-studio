# Optional local edit helper

Use this for an episode with integer fps when the existing editor lacks a cue sheet or a render comparison. The helper uses Python 3.10+ and the standard library. The MP4 check also uses ffprobe. It never changes an episode, fetches media, contacts a service or records approval. Set TOOLS to the absolute scripts directory inside the resolved faceless-studio skill and work in the episode directory.

## Inputs

Create edit.json beside the assets. The following is an illustrative one-second fixture. Replace the files, dimensions, cues and evidence with the actual episode data.

```json
{
  "width": 1080, "height": 1920, "fps": 30, "frames": 30,
  "audio": "mix.wav", "words": "words.json", "caption_ends": [2, 3],
  "assets": {
    "mix.wav": {"rights": "original", "evidence": "rights.md#voice-and-mix"},
    "a.png": {"rights": "original", "evidence": "rights.md#opening"},
    "b.png": {"rights": "original", "evidence": "rights.md#answer"}
  },
  "shots": [
    {"at": 0, "visual": "Present the question", "image": "a.png"},
    {"at": "word:3", "visual": "Reveal the diagram", "image": "b.png"}
  ]
}
```

The corresponding words.json uses seconds on the mixed audio clock.

```json
[
  {"word": "Look", "start": 0.05, "end": 0.24},
  {"display": "up.", "start": 0.25, "end": 0.42},
  {"display": "Why?", "start": 0.56, "end": 0.92}
]
```

- Each shot starts at a zero-based frame or a one-based word number written as `word:N`. Round word starts to the nearest frame. Start the first shot at frame 0. Two cuts on the same frame are rejected. In the example the reveal starts on frame 17 and lasts 13 frames. The total includes the intended tail.
- Use one nonoverlapping entry per displayed word. Attach punctuation to its word. Prefer `display` for corrected spellings. Merge phonetic fragments before assigning numbers. Each `caption_ends` value is the last word number of a phrase. Include every word once. Omit this list for no subtitles. Omit `words` for a frame-only plan and omit `audio` for a silent video.
- Declare the final mix and each image in `assets`. For motion and documentary work, use `uses` on each shot for a list of additional local media paths, such as interview excerpts. Record these in `assets` too. Generated geometry can use a visual description alone. Rights values are `original`, `owned`, `licensed`, `permitted` or `public-domain`. Link evidence in the ledger. The helper checks file presence and record fields. A person must verify the evidence, permitted use and attribution.
- Keep all referenced files inside the episode. Preserve separate versions of the approved voice, final mix and corrections. Rebuild after timing changes.

## Run

Preview the plan on stdout. Save successful output beside edit.json under fresh names. The commands below use a subshell with overwrite protection. Choose new names after a failed export.

```sh
python3 "$TOOLS/edit.py" edit.json
( set -C && python3 "$TOOLS/edit.py" edit.json > timeline.json )
( set -C && python3 "$TOOLS/edit.py" edit.json --srt > captions.srt )
```

For an edit made entirely of still images and optional mixed audio, run the following command. Use a separate editor for moving footage, layering, rendered graphics or burned-in captions. The stills editor uses only each shot's image and duration.

```sh
python3 "$TOOLS/compose.py" timeline.json preview.mp4
```

For any matching MP4, provide the render path relative to the episode.

```sh
python3 "$TOOLS/edit.py" edit.json --check preview.mp4
```

The check compares dimensions, average frame rate, decoded frame count, number of audio and video tracks and track durations within one frame. Record the returned SHA-256 in review.md. It cannot prove that the correct take was used, inspect the visuals or assess the mix. Complete the [playback checklist](methods.md#review-the-rendered-file) separately.
