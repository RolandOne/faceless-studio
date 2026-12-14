---
name: studio-produce
description: Produce or resume a single faceless video or private pilot. Build a sourced script, voice sample, storyboard, original 2D images or rendered scenes, timed edit and reviewed master using the channel's own style and tools.
---

# Episode production

Use the selected channel's profile, style version and episode folder. A pilot can use the selected draft style. All work stays local. If a mature production chain exists, follow its own file contracts, resource limits and technical checks. Honor each channel’s style and cleanup rules independently. Use the medium the owner chose even when it is absent from the examples below.

## Before spending render time

1. Pick one question and a payoff. Save facts.md with a credible source and scope for each material claim. Verify numbers, units and examples. Write script.txt as natural speech in the selected language. Put a visual hook in the first beat. Save three title options and a short description with credit and source links.
2. For narrated formats, produce a short voice audition using the channel's permitted voice tool. Verify pronunciation, actual duration and word timings. Show the script, voice file and titles for approval. Record the decision and any limits. For silent formats, approve a timed visual beat sheet instead. An approved batch may cover this step. Avoid paid generation without explicit permission.
3. Build shots.md from narration timings. For each beat specify start/end, spoken phrase, exact visual change, camera or illustration layers, asset origin and caption safe area. Keep a rights ledger. Use owned, permitted or original assets. Stop for incompatible licenses. Verify rights even when monetization is off.

## Optional production techniques

- **ChatGPT 2D** — Generate individual, consistent original illustrations from approved references. Keep backgrounds and subject layers when useful. Check character proportions, object continuity and frame order. Typeset precise words and numerical labels separately. Sequence the illustrations with narration, captions and intentional cuts. A Blender installation is unnecessary. The bundled compose.py makes a timed still-image edit.
- **Motion graphics** — Use a suitable deterministic renderer for exact geometry or data. Verify values and geometry at keyframes. Add exact labels after laying out the graphics.
- **3D** — Use Blender or Three.js where perspective or a mechanism matters. Prepare physically plausible geometry, lighting and movement. Test inexpensive previews and keyframes before a full pass. Use the shared queue. Record frame rate, resolution, seed and build commands. Use generated stills for concept references only.
- **Hybrid** — Use original illustrations or textures with separately rendered motion. Match lighting and timing. Keep the mechanical or mathematical explanation accurate and independently editable.

## Edit, review and deliver

Use the selected editor, such as Remotion or FFmpeg, to composite, mix narration and effects, synchronize captions and verify the ending. For timed 2D cuts run `python3 "$TOOLS/compose.py" timeline.json master.mp4` with the companion tool directory. Use a distinct version folder for revisions. Keep transient frames under scratch/ and originals outside it.

Check a real decode, dimensions, duration, frame rate, audio tracks, loudness against the channel target, caption placement, blank frames, continuity and phone readability. Inspect keyframes and play the final cut. Review facts, licenses and style separately. Repair at the failing step, rerun checks and disclose remaining flaws. Never claim visual review from file metadata alone.

Hand over the actual master, review.md, titles, credits, caption and thumbnail. Show a private preview. Wait for release approval for this exact version, date and destination. A style preference, completed render or automated quality score does not grant release permission.
