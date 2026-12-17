from pathlib import Path
import shutil

FOLDERS = {
    "Images": [".jpg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov"],
}

def organize(folder):
    for file in Path(folder).iterdir():
        if file.is_file():
            for name, exts in FOLDERS.items():
                if file.suffix.lower() in exts:
                    dest = Path(folder) / name
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(file), dest / file.name)
                    break

folder = input("Folder to organize: ")
organize(folder)
print("Done!")
