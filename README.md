# Faceless Studio

A portable set of six Codex skills for running multiple video channels. Each channel starts with a blank brief. Its owner decides what to make, who it serves, what it looks and sounds like, how to produce it and where to publish it.

## Start here

Open this checkout as a project, or link the suite into an existing project on macOS or Linux with Python 3.10 or newer.

```sh
python3 install.py /path/to/your/project
```

The installer creates relative links in the project's .agents/skills directory. It leaves existing skills in place and stops on name conflicts. Keep this checkout in place while the links are in use. Start a new session in the target project if the skills are not listed yet.

**First prompt**

> Use $faceless-studio to start a new channel from a blank brief. Ask who I want to reach and what I want them to get from the channel. Let me choose the creative direction. Research real channels and show original mockups before we make a pilot. Keep everything private.

If you already have a style, supply it directly. No preset library, niche, geography, renderer, platform or schedule is selected at installation. The operator can work on an individual phase without opening accounts or running the whole workflow.

## How the skills work together

```mermaid
flowchart TD
    A["Owner's brief"] --> B["faceless-studio · portfolio and priorities"]
    B --> C["studio-research · channels, evidence and audience gaps"]
    C --> D["studio-design · concepts and mockups"]
    D --> E{"Owner selects a direction"}
    E -->|Revise| D
    E -->|Select| F["studio-produce · private pilot"]
    F --> G{"Owner approves style"}
    G -->|Revise| D
    G -->|Approve| H["Save a versioned channel profile"]
    H --> I["studio-release · account checks and calendar"]
    I --> J["studio-produce · script and timing, visuals, edit and QA"]
    J --> K{"Approve exact cut and destinations"}
    K -->|Hold or revise| J
    K -->|Approve| L["studio-release · schedule and verify each post"]
    L --> M["studio-review · results and eligible cleanup"]
    M -->|Next topics and tests| B
```

| Entry point | What it owns |
| --- | --- |
| [faceless-studio](skills/faceless-studio/SKILL.md) | Portfolio calendar, priorities, handoffs and shared compute |
| [studio-research](skills/studio-research/SKILL.md) | Public references, audience research and a differentiated content plan |
| [studio-design](skills/studio-design/SKILL.md) | Original channel boards, keyframes, owner selection and a private pilot |
| [studio-produce](skills/studio-produce/SKILL.md) | Sourcing, script, sound or silence, chosen visual method, editing and review |
| [studio-release](skills/studio-release/SKILL.md) | Brand setup, approval, account checks, scheduling and withdrawals |
| [studio-review](skills/studio-review/SKILL.md) | Matched-age analytics, editorial feedback and authorized cleanup |

## Making a Short

Start with the brief, a script or a permitted local recording. The [production guide](skills/studio-produce/references/methods.md) covers clip selection, documentary sourcing, original illustrations, motion graphics, 3D, audio and playback review. Pick the sections that fit the channel.

> Use $studio-produce to plan a private Short from my approved script. Compare two local narrator readings on the same passage. Pause for my choice, then time scenes and phrase captions to the chosen reading. Check the rendered video against the plan and show me the evidence.

The optional [edit helper](skills/studio-produce/references/edit.md) converts word timestamps or frame cues to a timeline and SRT, checks local asset records and compares an MP4 with the expected timing and tracks. The timeline works with the bundled stills editor or as input to your own renderer. The helper works offline and does not approve or publish anything.

## Local data and tools

Keep working files in a private directory outside this checkout. Only the reusable instructions, blank forms, code and tests belong in the repository. The [blank profile](skills/faceless-studio/assets/profile.json) and [style brief](skills/faceless-studio/assets/STYLE.md) belong to one channel after initialization. Each release decision is bound to its channel, master, metadata, style, destination accounts and time.

```sh
TOOLS="$PWD/skills/faceless-studio/scripts"
python3 "$TOOLS/studio.py" --help
python3 "$TOOLS/studio.py" --root "$DATA" init "$CHANNEL"
python3 "$TOOLS/studio.py" --root "$DATA" status
```

Set DATA to your private absolute workspace path and CHANNEL to your channel slug first. See the [operating guide](skills/faceless-studio/references/operations.md) for calendar, package, approval, preflight, receipt, withdrawal, analytics and cleanup commands.

The local ledger uses the Python standard library. An optional FFmpeg helper assembles stills and optional audio. Live channel research, image creation, rendering, scheduling and posting require suitable tools and the owner's permissions in the host session. Installing this package creates no remote accounts, background tasks, API connections or public content.

## Verify the package

```sh
python3 -B -m unittest discover -s tests -v
```

Tests use temporary channel folders and generated fixtures. The editing test runs when FFmpeg and ffprobe are available. No test logs in or publishes.
