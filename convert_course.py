# /// script
# dependencies = ["natsort"]
# ///
import argparse
import logging
import shutil
import subprocess
from pathlib import Path
from natsort import natsorted

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

def run_cmd(cmd):
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        logger.error(f"Error: {e}")
        return False

def get_converter():
    for tool in ["dwebp", "magick", "convert", "sips"]:
        if shutil.which(tool): return tool
    return None

def convert_image(src, converter):
    dst = src.with_suffix(".jpg")
    logger.info(f"Converting {src.name} -> {dst.name}")
    if converter == "dwebp": return run_cmd(["dwebp", str(src), "-o", str(dst)])
    if converter in ["magick", "convert"]: return run_cmd([converter, str(src), str(dst)])
    if converter == "sips": return run_cmd(["sips", "-s", "format", "jpeg", str(src), "--out", str(dst)])
    return False

def process_images(folder, delete=False):
    converter = get_converter()
    if not converter: return logger.error("No image converter found.")
    for f in folder.glob("**/*.webp"):
        if convert_image(f, converter) and delete: f.unlink()

def generate_epub(input_dir, output_file, cover=None):
    if not shutil.which("pandoc"): return logger.error("Pandoc not found.")
    md_files = natsorted([str(f) for f in input_dir.glob("*.md") if f.name not in ["index.md", "about.md"]])
    if not md_files: return logger.error("No markdown files found.")

    cmd = ["pandoc", "-o", str(output_file), "--toc", "--toc-depth=2", "--epub-chapter-level=1",
           "--metadata", "title=Cure Dolly's Japanese Courses", "--metadata", "author=Cure Dolly"]
    if cover and Path(cover).exists(): cmd.append(f"--epub-cover-image={cover}")
    cmd.extend(md_files)
    
    logger.info(f"Generating EPUB: {output_file}")
    if run_cmd(cmd): logger.info("✅ Done!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")
    
    img = sub.add_parser("images")
    img.add_argument("folder", type=Path)
    img.add_argument("--delete", action="store_true")
    
    epub = sub.add_parser("epub")
    epub.add_argument("--input", type=Path, default="courses")
    epub.add_argument("--output", type=Path, default="cure-dolly-japanese-courses.epub")
    epub.add_argument("--cover", type=str, default="public/background.jpg")
    
    args = parser.parse_args()
    if args.cmd == "images": process_images(args.folder, args.delete)
    elif args.cmd == "epub": generate_epub(args.input, args.output, args.cover)
    else: parser.print_help()
