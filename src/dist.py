"""يجمع ملفات الموقع فقط في dist/ للرفع على Cloudflare:  python src/dist.py"""
import pathlib, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist"
OUT.mkdir(exist_ok=True)
for name in ["index.html", "404.html", "robots.txt", "sitemap.xml", "site.webmanifest",
             "assets", "fire", "valves", "pipes", "gauges"]:
    src = ROOT / name
    if src.is_dir():
        shutil.copytree(src, OUT / name, dirs_exist_ok=True)
    else:
        shutil.copy2(src, OUT / name)
files = [p for p in OUT.rglob("*") if p.is_file()]
print(len(files), "files,", round(sum(p.stat().st_size for p in files) / 1e6, 1), "MB")
