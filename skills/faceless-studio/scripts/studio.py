#!/usr/bin/env python3
"""Local studio ledger for macOS/Linux. Never logs in, uploads or posts."""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
import time
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ASSETS = Path(__file__).resolve().parents[1] / "assets"
UTC = dt.timezone.utc


def require(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def slug(s):
    require(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", s), "Use a lowercase slug")
    return s


def read(p):
    return json.loads(p.read_text(encoding="utf8"))


def save(p, value):
    temp = p.with_suffix(".tmp")
    with temp.open("x", encoding="utf8") as out:
        json.dump(value, out, indent=2, ensure_ascii=False)
        out.write("\n")
    temp.replace(p)


def digest(path):
    require(path.is_file() and path.resolve() == path and path.stat().st_size, f"Missing or unsafe file {path}")
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def clock(day, profile):
    zone = ZoneInfo(profile["timezone"])
    local = dt.datetime.combine(dt.date.fromisoformat(day), dt.time.fromisoformat(profile["local_time"]))
    stamp = local.replace(tzinfo=zone)
    require(stamp.utcoffset() == stamp.replace(fold=1).utcoffset(), "Ambiguous or nonexistent local time")
    return stamp.isoformat()


def package(ch, job, day):
    """Bind the actual channel, route, style, files, accounts and time into a single approval."""
    profile = read(ch / "profile.json")
    require(profile.get("style_version") and digest(ch/"STYLE.md")!=digest(ASSETS/"STYLE.md"),
            "Save the owner’s chosen style and version before staging")
    detail = read(job / "release.json")
    targets = detail["destinations"]
    require(isinstance(targets, dict) and targets, "Specify at least one destination")
    for platform, meta in targets.items():
        slug(platform)
        require(isinstance(meta, dict) and all(isinstance(meta.get(k),str) and meta[k].strip()
                for k in ("account_id", "title", "caption", "visibility")), "Incomplete destination metadata")
        require(meta["account_id"] == profile["platforms"].get(platform), "Wrong account for this profile")
    files = ["master.mp4", "review.md", "release.json"]
    if "cover" in detail:
        require(detail["cover"] in ("cover.png", "cover.jpg"), "Use cover.png or cover.jpg")
        files.append(detail["cover"])
    data = dict(channel=ch.name, episode=job.name, day=day, at=clock(day,profile),
                profile=digest(ch/"profile.json"), style=digest(ch/"STYLE.md"),
                files={name:digest(job/name) for name in files},
                accounts={k:v["account_id"] for k,v in targets.items()})
    data["fingerprint"] = hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
    return data


def checked(ch, job, slot, approved=True):
    require(slot["state"] == ("approved" if approved else "review"), "Slot has no matching decision")
    require(package(ch,job,slot["day"]) == slot["package"], "Files, style, account or time changed. Hold and restage.")
    require(not (job/"BUSY").exists(), "Build active")


def clean(ch, job, slot, apply):
    checked(ch,job,slot)
    work = job/"scratch"
    require(not (job/"KEEP_BUILD").exists(), "Build protected")
    require(work.resolve()==work, "Unsafe scratch directory")
    cutoff = slot["staged_ns"]
    targets = []
    for p in work.rglob("*"):
        rel = p.relative_to(work).as_posix()
        if not re.fullmatch(r"(?:frames/(?:[\w-]+/)*f\d+\.png|judge\d+/[\w-]+\.(?:jpg|png)|pre-fix\d+\.mp4)",rel):
            continue
        s = p.lstat()
        require(p.resolve()==p and p.is_file() and s.st_nlink==1, "Linked or invalid scratch file")
        require(s.st_mtime_ns <= cutoff, "New work detected")
        targets.append((p,s))
    free = shutil.disk_usage(ch).free
    if apply and targets:
        checked(ch,job,slot)
        for p,s in targets:
            require(not any((job/k).exists() for k in ("BUSY","KEEP_BUILD")), "Cleanup paused")
            t=p.lstat()
            require(p.resolve()==p and (s.st_ino,s.st_mtime_ns,s.st_size,s.st_nlink)==
                    (t.st_ino,t.st_mtime_ns,t.st_size,t.st_nlink), "File changed")
            p.unlink()
    return dict(applied=apply,files=len(targets),bytes=sum(s.st_size for _,s in targets),
                free_before=free,free_after=shutil.disk_usage(ch).free)


def run(root, a):
    op=a.command
    if op=="status":
        result=[]
        for cal in sorted(root.glob("*/calendar.json")):
            require(cal.resolve()==cal, "Unsafe calendar path")
            for day,slot in sorted(read(cal).items()):
                result.append(dict(channel=cal.parent.name,day=day,at=slot["at"],episode=slot.get("episode"),
                                   state=slot["state"],posts={k:v["state"] for k,v in slot.get("posts",{}).items()}))
        return dict(free_bytes=shutil.disk_usage(root).free,calendar=sorted(result,key=lambda r:dt.datetime.fromisoformat(r["at"])))
    ch = root/slug(a.channel)
    require(ch.resolve()==ch, "Unsafe channel path")
    calendar = ch/"calendar.json"
    if op=="init":
        ch.mkdir(mode=0o700)
        (ch/"episodes").mkdir()
        save(ch/"profile.json", read(ASSETS/"profile.json"))
        shutil.copyfile(ASSETS/"STYLE.md",ch/"STYLE.md")
        save(calendar,{})
        return str(ch)
    require(calendar.resolve()==calendar,"Unsafe calendar path")
    slots=read(calendar)
    profile=read(ch/"profile.json")
    if op=="plan":
        require(profile.get("timezone") and profile.get("local_time") and profile.get("weekdays"),
                "Choose timezone, local_time and weekdays in profile.json before planning")
        require(all(type(n) is int and 1<=n<=7 for n in profile["weekdays"]), "Use ISO weekdays 1–7")
        start=dt.date.fromisoformat(a.start)
        require(1<=a.days<=366, "Choose 1 to 366 days")
        added=[]
        for i in range(a.days):
            d=start+dt.timedelta(days=i)
            if d.isoweekday() in profile["weekdays"] and str(d) not in slots:
                slots[str(d)]=dict(at=clock(str(d),profile),day=str(d),state="open")
                added.append(str(d))
        save(calendar,slots)
        return dict(added=added)
    require(a.day in slots, "Plan the day first")
    slot=slots[a.day]
    now=dt.datetime.now(UTC)
    stamp=now.isoformat()
    name=slug(a.episode if op=="stage" else slot.get("episode",""))
    job=ch/"episodes"/name
    require(job.resolve()==job,"Unsafe episode path")
    if op=="stage":
        require(slot["state"] in {"open","review","withdrawn"},"Withdraw current approval before replacing a cut")
        require(all(x["state"]=="removed" for x in slot.get("posts",{}).values()),"Reconcile existing posts first")
        require(not (job/"BUSY").exists(), "Build active")
        pack=package(ch,job,a.day)
        require(dt.datetime.fromisoformat(pack["at"])>now, "Choose a future date")
        for s in slots.values():
            old=s.get("package",{})
            if old.get("files",{}).get("master.mp4")==pack["files"]["master.mp4"]:
                require(s is slot and s["state"]=="review","Duplicate or withdrawn cut")
            require(pack["files"]["master.mp4"] not in s.get("retired",[]),"Withdrawn cut")
        slot.update(episode=name,state="review",package=pack,at=pack["at"],posts={},staged_ns=time.time_ns())
        slot.pop("approval",None)
        result=pack
    elif op=="approve":
        checked(ch,job,slot,False)
        require(a.fingerprint==slot["package"]["fingerprint"] and a.evidence.strip(),"Approval mismatch")
        require(dt.datetime.fromisoformat(slot["at"])>now, "Slot expired")
        slot.update(state="approved",approval=dict(when=stamp,evidence=a.evidence))
        result="Approval recorded locally"
    elif op=="withdraw":
        require(slot["state"] in ("approved","review"),"Nothing to withdraw")
        slot["state"]="withdrawn"
        slot.setdefault("retired",[]).append(slot["package"]["files"]["master.mp4"])
        result={"blocked":True,"reconcile_externally":[k for k,v in slot["posts"].items() if v["state"]!="removed"]}
    elif op=="cleanup":
        result=clean(ch,job,slot,a.apply)
        if not a.apply or not result["files"]:
            return result
    else:
        platform=slug(a.platform)
        require(platform in slot["package"]["accounts"], "Destination outside approved package")
        previous=slot["posts"].get(platform,{}).get("state")
        if op=="preflight":
            checked(ch,job,slot)
            require(dt.datetime.fromisoformat(slot["at"])>now, "No automatic backfill")
            require(not previous, "Receipt already exists. Reconcile manually.")
            require(a.account_id==slot["package"]["accounts"][platform],"Active account mismatch")
            return dict(state="local checks passed",at=slot["at"],account=a.account_id,
                        master=str(job/"master.mp4"),next="Check native drafts, schedules and posts before uploading")
        if op=="record":
            require(a.evidence.strip(),"Provide receipt or removal evidence")
            if a.state=="removed":
                require(slot["state"]=="withdrawn" and previous in ("scheduled","live"),"Withdraw before recording removal")
            else:
                checked(ch,job,slot)
                require(previous is None or (previous=="scheduled" and a.state=="live"),"Duplicate or invalid transition")
                if a.state=="live":
                    require(a.evidence.startswith("https://"),"Provide the verified public URL")
            slot["posts"][platform]=dict(state=a.state,evidence=a.evidence,checked=stamp)
            result=slot["posts"][platform]
        elif op=="metric":
            require(previous=="live","Only measure a confirmed live post")
            require(a.views>=0 and a.hours>0 and math.isfinite(a.hours),"Invalid age or views")
            require(a.viewed is None or (math.isfinite(a.viewed) and a.viewed>=0),"Invalid percentage")
            result=dict(platform=platform,age_hours=a.hours,views=a.views,average_viewed_pct=a.viewed,
                        net_subscribers=a.subs,subs_per_1000=round(1000*a.subs/a.views,3)
                        if a.views and a.subs is not None else None,recorded=stamp,episode=name)
            slot.setdefault("metrics",[]).append(result)
    slot.setdefault("history",[]).append(dict(time=stamp,operation=op,episode=name,detail=result))
    save(calendar,slots)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,required=True,help="Private workspace directory")
    commands=p.add_subparsers(dest="command",required=True)
    def sub(name,*keys):
        command=commands.add_parser(name)
        for key in keys:
            command.add_argument(key)
        return command
    sub("status")
    sub("init","channel")
    sub("plan","channel","start").add_argument("--days",type=int,default=30)
    sub("stage","channel","day","episode")
    sub("approve","channel","day","fingerprint","evidence")
    sub("withdraw","channel","day")
    sub("preflight","channel","day","platform","account_id")
    rec=sub("record","channel","day","platform")
    rec.add_argument("state",choices=["scheduled","live","removed"])
    rec.add_argument("evidence")
    metric=sub("metric","channel","day","platform")
    metric.add_argument("hours",type=float)
    metric.add_argument("views",type=int)
    metric.add_argument("--viewed",type=float)
    metric.add_argument("--subs",type=int)
    sub("cleanup","channel","day").add_argument("--apply",action="store_true")
    a=p.parse_args()
    workspace = a.root.expanduser()
    if not workspace.is_absolute():
        p.error("Choose an absolute private workspace path")
    root=workspace.resolve()
    os.umask(0o077)
    root.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (root/".studio.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        print(json.dumps(run(root,a),indent=2,ensure_ascii=False))


if __name__=="__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, ZoneInfoNotFoundError) as exc:
        sys.exit(f"Stopped • {exc}")
