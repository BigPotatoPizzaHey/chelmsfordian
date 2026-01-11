from pathlib import Path
import re
from PIL import Image

out = Path("out")  # This is actually the input

for root, dirs, files in out.walk():
    if not re.match(r"\d\d\d\d-\d\d", root.name):
        continue
    
    files = [file for file in files if ".pdf" not in file]
    files.sort(key=lambda x: int(re.match(r"[-\d]*", x).group()))
    if "-1" in files[0]:
        files.append(files.pop(0))
    images = [Image.open(root / file) for file in files if ".pdf" not in file] 
    
    images[0].save(
        root / f"{root.name}.pdf", "PDF", save_all=True, append_images=images[1:], resolution=100.0
    )
    
