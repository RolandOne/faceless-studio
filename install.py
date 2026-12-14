"""Link this suite into a specific project's .agents/skills directory without overwrites."""
import argparse
import os
from pathlib import Path

def install(project):
    if not project.is_dir():
        raise SystemExit("Choose an existing project directory.")
    source = Path(__file__).resolve().parent / "skills"
    dest = (project / ".agents" / "skills").resolve()
    skills = sorted(p.parent for p in source.glob("*/SKILL.md"))
    if not skills:
        raise SystemExit("No skills found.")
    pending = []
    for skill in skills:
        target = dest / skill.name
        if target.resolve() == skill:
            continue
        if target.exists() or target.is_symlink():
            raise SystemExit(f"Already occupied, no changes made: {target}")
        pending.append((skill, target))
    dest.mkdir(parents=True, exist_ok=True)
    for skill, target in pending:
        target.symlink_to(os.path.relpath(skill, dest), target_is_directory=True)
    for skill in skills:
        if (dest / skill.name).resolve(strict=True) != skill:
            raise SystemExit(f"Link check failed for {skill.name}")
    print(f"{len(pending)} new links, {len(skills)} verified in {dest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    install(parser.parse_args().project.expanduser())
