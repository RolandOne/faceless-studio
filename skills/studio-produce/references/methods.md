# Production methods

Read the relevant section for the chosen format. Mix methods only when each contributes something viewers can understand. Keep the working files and review evidence in the current episode.

## Documentary and factual explainers

- Map the hook, explanation and payoff to evidence in facts.md. Give each material claim a direct source, relevant passage or timestamp, scope and caveat. Separate observations from predictions, reconstructions and illustrations.
- For each asset log its local file, creator, original URL or creation recipe, permitted use, evidence, attribution and any territory, term, editing or monetization limits. Check the actual image or clip's license. Keep graphics, voice, expert recordings, music and fonts in scope. Remove unresolved assets from the edit.
- Prefer a genuine observation when the claim is about what was seen. Use a labeled reconstruction or a controlled diagram when explaining a mechanism. Keep comparisons matched in scale, orientation and starting conditions. Show the consequence as an original demonstration. Avoid implying an expert appeared in or endorsed the video.

## Interview and podcast excerpts

1. Review a permitted recording with context on either side. For each candidate note the source file and timebase, speaker, exact in/out times, question answered, necessary qualifiers, rights evidence and the original explanation or demonstration the channel will add. Distinguish a transcript-only lead from verified footage.
2. Choose a self-contained moment. Reject ambiguous pronouns, clipped sentences, missing negations and cuts that change the speaker's meaning. If the recording is unavailable or uncleared, use an independently sourced, attributed paraphrase and original visuals where appropriate. Do not imitate a speaker's voice.
3. For an authorized local excerpt, use the editor's precise trim or this optional FFmpeg working-copy command. Set IN to the source start in seconds, LENGTH to out minus in, SOURCE to the local recording and CUT to a fresh episode MP4. The example expects a video and an audio track. Keep the original.

       ffmpeg -nostdin -n -ss "$IN" -i "$SOURCE" -t "$LENGTH" -map 0:v:0 -map 0:a:0 -c:v libx264 -crf 17 -c:a aac -b:a 192k "$CUT"

4. Watch both edges. Check breaths and syllables against the original and transcribe the assembled dialogue again if possible. Reframe per speaker or use a composed layout for wide material. Inspect faces, graphics and captions at every crop change. Derive subtitle times from the final dialogue edit.

## Illustrated scenes and stills

When requested, generate original illustrations with ChatGPT Images using approved references. Maintain continuity of shapes, proportions, lighting and screen direction. Keep labels and typography editable. Preserve layers where needed. Inspect adjacent frames together and use purposeful cuts. For a timed stills preview, see [the helper](edit.md).

## Motion graphics and 3D

For Remotion, HTML, SVG or another deterministic renderer, store scene data separately from drawing code. Derive animation progress from the current frame and the scene's frame span. Anchor each reveal to the word or action it explains. Keep diagram geometry, units, labels and typography independently testable.

Use Blender or Three.js when depth or a physical mechanism matters. Validate dimensions, motion, camera and lighting in a low-cost preview. Check intermediate frames for clipping and implausible transitions. Keep seeds, frame rate, resolution and render commands. Use the existing shared render queue. Use concept stills as references when actual 3D motion is required.

For hybrids, match framing and light at the transition from footage to illustration. Use the same clock and color conventions for all layers. Test the join at playback speed.

## Sound and captions

Choose intelligibility first. Check the dry dialogue on its own and again over the music. Lower the bed during speech and let it recover during gaps without audible pumping. Use effects to explain visible events. Watch for clicks, cut breaths, unintended dead air and a truncated tail. Measure integrated loudness and true peak on the encoded master against the channel target. For an audio track, an optional local measurement is

    ffmpeg -nostdin -hide_banner -i "$MASTER" -map 0:a:0 -af ebur128=peak=true -f null -

Use natural phrase breaks. Inspect the widest caption and any proper names and numbers at phone size. Keep captions clear of controls and evidence in the picture. SRT is a sidecar. Render it or use the selected caption engine if the brief requires visible text in the video.

## Review the rendered file

Use a fresh pass through the actual export. Build a table in review.md with one row per brief requirement, expected result, observed result, timecode or measurement, and pass, fix or unchecked. Preserve the final file hash. Never silently convert an unchecked item to a pass.

1. **Technical.** Decode the export. Compare dimensions, frame count, timing, stream layout, codec, audio sync and mix with the brief. Inspect actual frames at cuts, the first and last moments and the longest caption. Check for blanks, freezes and unintended crops. The optional helper checks only part of this list.
2. **Editorial.** Watch with sound, then muted. Can the viewer understand the opening, follow the reasoning and see the payoff? Check caption drift, continuity, pace, missing words and ending. If available, compare a fresh transcript of the mix against the approved speech. Investigate differences by listening.
3. **Source and style.** Recheck claims, all used assets, attributions, expert context, synthetic media disclosures and approved visual identity. Confirm every external source and every relevant permission before release planning.
4. **Fix and repeat.** Identify the earliest faulty input, preserve the previous cut and regenerate affected outputs only. Recheck the final exported file. State any missing checks or disputed facts and keep the cut private.
