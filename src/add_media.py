"""يضغط صور وفيديوهات منتج ويضعها في الموقع:
    python src/add_media.py <product-id> <ملفات...>      صور وفيديوهات منتج
    python src/add_media.py reel <reel-id> <video>       فيديو لقسم الفيديوهات
ثم:  python src/build.py"""
import pathlib, subprocess, sys
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "media"
VIDEO = {".mp4", ".mov", ".webm", ".mkv"}


def video(src, dst, poster=False):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", "scale='min(720,iw)':-2",
                    "-c:v", "libx264", "-crf", "28", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-map_metadata", "-1", str(dst)], check=True)
    if poster:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(dst), "-frames:v", "1",
                        str(dst.with_suffix(".webp"))], check=True)


def image(src, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((1200, 1200))
    im.save(dst, "WEBP", quality=80, method=6)


def main(args):
    if len(args) < 2:
        sys.exit(__doc__)
    if args[0] == "reel":
        d = ROOT / "reels"
        d.mkdir(parents=True, exist_ok=True)
        video(pathlib.Path(args[2]), d / f"{args[1]}.mp4", poster=True)
        return
    d = ROOT / args[0]
    d.mkdir(parents=True, exist_ok=True)
    n = len([p for p in d.iterdir() if p.suffix in (".webp", ".mp4")])
    for f in map(pathlib.Path, args[1:]):
        n += 1
        if f.suffix.lower() in VIDEO:
            out = d / f"v{n:02}.mp4"
            video(f, out)
        else:
            out = d / f"{n:02}.webp"
            image(f, out)
        print(out.relative_to(ROOT), f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
