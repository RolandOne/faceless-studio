# Studio operations

Use the actual directory of the faceless-studio skill. The helper runs locally on Python 3.10+ on macOS or Linux. The optional still-image editor uses FFmpeg with libx264 and ffprobe. Neither tool calls a platform API. The owner can use any other production engine.

## Start blank

Set TOOLS to the absolute path of the skill's scripts directory and DATA to an owner-selected private folder outside the repository. In these examples CHANNEL and EPISODE are user-selected lowercase slugs, DAY is a future ISO calendar date, PLATFORM is a destination key, ACCOUNT is its public account ID and PROOF is a nonsecret decision or receipt reference. Replace variables using actual evidence.

    S="$TOOLS/studio.py"
    python3 "$S" --root "$DATA" init "$CHANNEL"

The new channel contains an empty calendar, blank profile, blank STYLE.md and an episodes directory. Leave unknowns blank. Each profile accepts arbitrary creative direction in its fields or additional keys. Record the selected medium in route as free text. Set the timezone to an IANA name, local_time to a 24-hour HH:MM string and weekdays to selected ISO weekday numbers (Monday is 1 and Sunday is 7). Set platforms to a map of destination keys and verified public account IDs. No passwords or tokens. Use a new style_version when the owner approves a revision and retain the previous brief.

    python3 "$S" --root "$DATA" plan "$CHANNEL" "$DAY" --days 30
    python3 "$S" --root "$DATA" status

Planning adds open days only. Existing slots retain their original time. Choose another open slot for a new cadence. All channels appear together in timestamp order. Use the existing ledger when a channel already has a native management system.

## Episode handoff

Create a unique version directory at DATA/CHANNEL/episodes/EPISODE. Put the master, review and metadata here. Use BUSY during generation and KEEP_BUILD to protect work. Keep all inputs and approved exports outside scratch/. No nested project links. Keep separate release versions in separate directories.

- master.mp4 contains the final approved candidate.
- review.md records the actual playback, fact, style, voice or silence, rights, export and disclosure checks. A nonempty file alone cannot establish review quality.
- release.json contains destinations keyed by the platform names in profile.json. Each destination must contain account_id, title, caption and visibility as nonempty strings. Include actual per-platform disclosure, audience, category, credits and monetization choices. The optional top-level cover field accepts cover.jpg or cover.png. All metadata is part of the approval.
- Optional [edit.json](../../studio-produce/references/edit.md) drives scene timing, subtitle export and MP4 checks. Use [production methods](../../studio-produce/references/methods.md) for clip selection, asset evidence and the playback checklist. These checks do not change calendar or approval state.
- Optional timeline.json for stills specifies owner-chosen numeric width, height and fps. shots is a list of objects with image (relative path) and exactly one duration field, frames (whole frames) or seconds (must produce whole frames). An optional audio field points to a local mixed track. Run the following from the episode folder for a timed rough cut. Captions and extra animation are separate creative tasks.

    python3 "$TOOLS/compose.py" timeline.json preview.mp4

## Approve and reconcile

    python3 "$S" --root "$DATA" stage "$CHANNEL" "$DAY" "$EPISODE"

Show the master, exact metadata, accounts, time, review and resulting fingerprint. Ask for approval if missing. Only after actual approval record the returned fingerprint and decision evidence.

    python3 "$S" --root "$DATA" approve "$CHANNEL" "$DAY" "$FINGERPRINT" "$PROOF"
    python3 "$S" --root "$DATA" preflight "$CHANNEL" "$DAY" "$PLATFORM" "$ACCOUNT"

A successful preflight checks local evidence. Verify the active account and search the creator library for existing matches. Only schedule through the authorized platform. Record the receipt after verifying the platform. Supply a live URL after publication. Never infer either state from an upload attempt.

    python3 "$S" --root "$DATA" record "$CHANNEL" "$DAY" "$PLATFORM" scheduled "$RECEIPT"
    python3 "$S" --root "$DATA" record "$CHANNEL" "$DAY" "$PLATFORM" live "$PUBLIC_URL"
    python3 "$S" --root "$DATA" metric "$CHANNEL" "$DAY" "$PLATFORM" "$AGE_HOURS" "$VIEWS"

Optional metric fields are --viewed for average percent viewed and --subs for net subscriber change. Blank means unknown. History stays local in calendar.json. The CLI relies on a trusted operator. It cannot authenticate chat decisions or read the current account itself.

## Withdrawal and storage

    python3 "$S" --root "$DATA" withdraw "$CHANNEL" "$DAY"

Withdrawal retires that master hash and stops local preflight. Reconcile every existing receipt in the platform UI. Only after authorized external removal is confirmed, record it separately per platform. A replacement must have a new master hash and new approval.

    python3 "$S" --root "$DATA" record "$CHANNEL" "$DAY" "$PLATFORM" removed "$PROOF"
    python3 "$S" --root "$DATA" cleanup "$CHANNEL" "$DAY"

Cleanup defaults to preview. After approval or upload, use --apply only when the owner authorized cleanup and the build is idle. It removes only known numbered files in scratch/frames, scratch/judgeN and scratch/pre-fixN.mp4 created before staging. It does not remove finished videos, review documents or active jobs. Never use cleanup errors as a reason to retry a platform action.
