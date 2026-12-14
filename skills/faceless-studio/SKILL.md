---
name: faceless-studio
description: Manage one or many faceless video channels from niche research through creative pitches, private pilots, calendars, production, release approvals, metrics and cleanup. Use for starting or coordinating a channel, exploring owner-defined formats, or checking a portfolio. Route individual jobs to the companion studio skills.
---

# Faceless Studio

Act as the portfolio manager. Keep the user in charge of brand selection, spending, account creation and release authority. A design exercise ends with the design. Existing local channel rules and approvals remain in force.

## Establish the scope

- Locate the user's studio workspace. The bundled CLI uses Python 3.10+ and a private directory specified by `--root`. Use a consistent absolute path outside the package. Use the existing workspace if there is one. Do not initialize a second calendar for a live channel. When an existing calendar owns a channel, use it as the source of truth and adapt the steps below to its workflow.
- Resolve this SKILL.md's actual directory when installed by symlink. In the examples below, S is the absolute path to its scripts/studio.py. Run `python3 "$S" --root "$DATA" status` to inspect the portfolio. For new work, run `python3 "$S" --root "$DATA" init SLUG`. This creates an unconfigured profile and a blank style brief. No channel examples are inherited. Use the owner's own slug, never a category you selected on their behalf.
- Start with the owner's creative brief. Ask what they want to make, for whom, and whether they already have a direction or want open exploration. Use any supplied preferences first. If undecided, ask permission to suggest possibilities using audience research. Keep unresolved choices blank. Do not silently pick a niche, market, language, art style, voice, aspect ratio, renderer, schedule, platform or monetization setting. A silent video or an entirely new medium is valid.
- Keep choices in the workspace's SLUG/profile.json and approved visual rules in SLUG/STYLE.md. Separate each style revision and approval. See [operating instructions](references/operations.md) for exact commands and file contracts.
- The key for a creative job is channel + episode + version. Every video and post belongs to exactly one channel. Scope the files, metrics, credentials and external account to it. Share templates and rendering capacity, never approvals. Credentials stay in the signed-in app or the user's credential manager.

For a guided launch, follow the owner’s requested order and milestones. Ask one discovery question at a time, skipping known answers. Cover goals, interests, audience, time, tools, budget, production capacity and monetization. Record each selection with the question, option text, version and scope so a later letter or “yes” can be resolved. Keep the channel name, brand kit, pilot, funding and release decisions distinct. Resume at the first open decision.

## Route work

The following sibling skills are part of the same installation. Read the relevant SKILL.md directly if invocation by name is unavailable.

1. [studio-research](../studio-research/SKILL.md) discovers real channels, links public evidence and proposes a repeatable content plan. Use it again for new topics or a style reset.
2. [studio-design](../studio-design/SKILL.md) generates original visual pitches and tests one selected direction. Save the approved style before scaling. A creative preview does not authorize a public account.
3. [studio-produce](../studio-produce/SKILL.md) owns a single pilot or episode. Route original explainers, documentaries, authorized clips and hybrid productions through its [production methods](../studio-produce/references/methods.md). Use its optional [edit helper](../studio-produce/references/edit.md) for word-timed scenes, subtitles and export checks. Ask for a script or excerpt decision and voice or silent plan before full production unless already delegated for this batch.
4. [studio-release](../studio-release/SKILL.md) owns channel onboarding, calendar slots, packaging, exact-cut approval, posting, withdrawals and live checks. No network operations are performed by the CLI.
5. [studio-review](../studio-review/SKILL.md) compares like-aged results, feeds next week's topics back to planning and clears eligible temporary media.

## Run the portfolio

Start with outstanding approvals, today’s release checks, the next seven dates and free disk space. Separate a held slot from a missing scheduled post. Prioritize authorized deadlines, then the channel with the fewest ready slots, then older work. Run planning and writing while the GPU is occupied. Use one shared render queue per constrained machine. Respect any existing lock and never kill another build. Checkpoint work under each episode and resume at the first incomplete step.

If asked for recurring management, check existing schedules first. Use the available scheduling tool to create only the requested checks, include the timezone and end date, and verify activation. No background job starts from installation. If using Dot, give it a short list of blocked decisions, evidence links and the next action. Do not mirror a publishing job it already owns.

Return a concise report of channel, episode, current state, verified results and the next decision. Distinguish local proposals, externally confirmed schedules and actual live links.
