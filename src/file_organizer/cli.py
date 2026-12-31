import argparse
from . import core
def main(argv=None):
    ap=argparse.ArgumentParser(prog="file-organizer",description="Organize folders, find dupes, sync backups (dry-run first).")
    sub=ap.add_subparsers(dest="cmd",required=True)
    p=sub.add_parser("organize"); p.add_argument("folder"); p.add_argument("--by",choices=["type","date"],default="type"); p.add_argument("--apply",action="store_true")
    p=sub.add_parser("dupes"); p.add_argument("folder")
    p=sub.add_parser("sync"); p.add_argument("src"); p.add_argument("dst"); p.add_argument("--apply",action="store_true")
    a=ap.parse_args(argv)
    if a.cmd=="organize":
        plan=core.plan_organize(a.folder,a.by)
        for s,d in plan: print(f"{s.name} -> {d.parent.name}/")
        print(f"{len(plan)} file(s)"+("" if a.apply else " (dry-run; add --apply to move)"))
        if a.apply: core.apply_plan(plan)
    elif a.cmd=="dupes":
        dupes=core.find_dupes(a.folder); wasted=0
        for fs in dupes.values():
            wasted+=fs[0].stat().st_size*(len(fs)-1); print(" = ".join(str(f) for f in fs))
        print(f"{len(dupes)} duplicate group(s), {wasted/1024:.1f} KB wasted")
    elif a.cmd=="sync":
        plan=core.plan_sync(a.src,a.dst)
        for s,t in plan: print(f"{s} -> {t}")
        print(f"{len(plan)} file(s) to copy"+("" if a.apply else " (dry-run; add --apply)"))
        if a.apply: core.apply_sync(plan)
    return 0
if __name__=="__main__": raise SystemExit(main())
