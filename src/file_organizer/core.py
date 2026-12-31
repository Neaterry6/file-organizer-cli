import hashlib, pathlib, shutil
CATEGORIES={"Images":{".jpg",".jpeg",".png",".gif",".webp",".svg",".bmp"},
"Videos":{".mp4",".mov",".mkv",".webm",".avi"},"Audio":{".mp3",".wav",".flac",".ogg",".m4a"},
"Documents":{".pdf",".doc",".docx",".txt",".md",".xls",".xlsx",".ppt",".pptx",".csv"},
"Archives":{".zip",".tar",".gz",".rar",".7z"},"Code":{".py",".js",".ts",".html",".css",".json",".java",".kt"}}
def category(path):
    ext=pathlib.Path(path).suffix.lower()
    for name,exts in CATEGORIES.items():
        if ext in exts: return name
    return "Other"
def plan_organize(folder,by="type"):
    import datetime
    folder=pathlib.Path(folder); plan=[]
    for f in sorted(folder.iterdir()):
        if not f.is_file(): continue
        if by=="date":
            d=datetime.datetime.fromtimestamp(f.stat().st_mtime); dest=folder/str(d.year)/f"{d.year}-{d.month:02d}"/f.name
        else: dest=folder/category(f)/f.name
        if dest!=f: plan.append((f,dest))
    return plan
def apply_plan(plan):
    moved=[]
    for src,dest in plan:
        dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.exists(): dest=dest.with_name(f"{dest.stem}-{hashlib.sha256(src.read_bytes()).hexdigest()[:6]}{dest.suffix}")
        shutil.move(str(src),str(dest)); moved.append((src,dest))
    return moved
def find_dupes(folder):
    groups={}
    for f in pathlib.Path(folder).rglob("*"):
        if f.is_file():
            h=hashlib.sha256(f.read_bytes()).hexdigest(); groups.setdefault(h,[]).append(f)
    return {h:fs for h,fs in groups.items() if len(fs)>1}
def plan_sync(src,dst):
    src,dst=pathlib.Path(src),pathlib.Path(dst); plan=[]
    for f in src.rglob("*"):
        if f.is_file():
            t=dst/f.relative_to(src)
            if not t.exists() or t.stat().st_size!=f.stat().st_size or t.stat().st_mtime<f.stat().st_mtime:
                plan.append((f,t))
    return plan
def apply_sync(plan):
    for s,t in plan:
        t.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(s,t)
    return len(plan)
