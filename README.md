# Image Cleaner

A small Windows tool that picks a folder and **deletes all image files inside it, including those in every subfolder**.

Useful for clearing out images from large folder trees (exports, downloads, project dumps) without opening each folder by hand.

## ⚠️ Read this first

**Deleted images may not be recoverable.** Please test on a copy of your data first, and make sure you have selected the correct folder before confirming.

## Download

**[⬇ Download the latest delete_images.exe](https://github.com/USERNAME/REPO/releases/latest/download/delete_images.exe)**

No installation and no Python needed. Just download and double-click.

> **Windows SmartScreen warning?** Because the app is not code-signed, Windows may show "Windows protected your PC". Click **More info → Run anyway**. The full source code is in this repository so you can check exactly what it does, or build it yourself (see below).

## How to use

1. Run `delete_images.exe`.
2. Select the folder you want to clean.
3. Confirm the prompt.
4. A summary shows how many images were deleted, and how many failed.

## What counts as an image

Files with these extensions (case-insensitive) are deleted:

`.jpg` `.jpeg` `.png` `.gif` `.bmp` `.tiff` `.tif` `.webp` `.heic` `.svg`

Everything else (documents, videos, PDFs, etc.) is **left untouched**. Folders themselves are not deleted, even if they end up empty.

## Behaviour

- Works through the **entire folder tree** starting from the selected folder.
- Only files whose extension matches the list above are removed.
- If a file cannot be deleted (in use, read-only, permission denied), it is skipped and counted as failed. The tool keeps going.
- A confirmation prompt appears before anything is deleted.

## Run from source

Requires Python 3.8+ (uses only the standard library: `os`, `tkinter`).

```bash
python main.py
```

## Build the .exe yourself

```bash
pip install pyinstaller
python -m PyInstaller --onefile --name delete_images main.py
```

The executable is created at `dist/delete_images.exe`.

## Requirements for the .exe

- Windows 10 or 11 (64-bit)
- Nothing else. Python is bundled inside the file.

## License

MIT. See [LICENSE](LICENSE).
