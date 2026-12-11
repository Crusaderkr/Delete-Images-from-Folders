import os
import subprocess
import time
import tkinter as tk
from tkinter import filedialog, messagebox

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".webp", ".tiff"
}

deleted_count = 0

def delete_images_fast(path):
    global deleted_count
    try:
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_file():
                    ext = os.path.splitext(entry.name)[1].lower()
                    if ext in IMAGE_EXTENSIONS:
                        try:
                            os.remove(entry.path)
                            deleted_count += 1
                        except:
                            pass
                elif entry.is_dir():
                    delete_images_fast(entry.path)
    except:
        pass

def clear_thumbnail_cache():
    subprocess.run(
        ["taskkill", "/f", "/im", "explorer.exe"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        shell=True
    )

    thumb_dir = os.path.join(
        os.environ["LOCALAPPDATA"],
        "Microsoft", "Windows", "Explorer"
    )

    try:
        for f in os.listdir(thumb_dir):
            if f.startswith("thumbcache_") and f.endswith(".db"):
                try:
                    os.remove(os.path.join(thumb_dir, f))
                except:
                    pass
    except:
        pass

    time.sleep(0.8)
    subprocess.Popen("explorer.exe", shell=True)

def pick_folder():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    folder = filedialog.askdirectory(title="Select folder to delete images from")
    root.destroy()
    return folder

if __name__ == "__main__":
    folder = pick_folder()

    if not folder or not os.path.isdir(folder):
        messagebox.showinfo("Cancelled", "No folder selected. Nothing was changed.")
        exit(0)

    start = time.time()
    delete_images_fast(folder)
    clear_thumbnail_cache()

    elapsed = round(time.time() - start, 2)
    messagebox.showinfo(
        "Completed",
        f"Deleted {deleted_count} images.\nTime taken: {elapsed} seconds."
    )
