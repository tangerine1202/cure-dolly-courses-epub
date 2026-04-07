# Cure Dolly's Japanese Courses EPUB Generator

This repository contains tools to generate an EPUB from a collection of Markdown files for the Cure Dolly's Japanese courses.

The course files and images are sourced from [Kellenok/cure-script](https://github.com/Kellenok/cure-script). Special thanks to the author for their work, which served as the foundation for this project.

## Prerequisites

- **Python 3.10+**
- **uv** (recommended for running the script and managing dependencies)
- **Pandoc** (required for EPUB generation)
- **WebP tools** (optional, for image conversion)

## Usage

The main entry point is `convert_course.py`. You can run it directly using `uv run`.

### Convert Images

Convert all WebP images in a folder to JPG:
```bash
uv run convert_course.py images ./media
```
To delete original WebP files after conversion:
```bash
uv run convert_course.py images ./media --delete
```

### Generate EPUB

Generate the course EPUB:
```bash
uv run convert_course.py epub --input courses --output cure-dolly-japanese-courses.epub
```
