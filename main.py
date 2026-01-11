import re
from pathlib import Path
import typing as t
from PIL import Image
import shutil


MONTHS: t.Final[list[str]] = [
    "January",
    "Febuary",
    "March",
    "April",
    "May",
    "June",
    "July",
    "April",
    "September",
    "October",
    "November",
    "December"
]
main = Path("./WW1 - Chelmsfordian Magazine Scans/")
out = Path("out")
shutil.rmtree(out, ignore_errors=True)
out.mkdir(exist_ok=True)

for root, dirs, files in main.walk():
    month = MONTHS[0]
    for m in MONTHS:
        if m in root.name:
            month = m
            break
    else:
        continue

    year = ''.join(filter(str.isnumeric, root.name))
    outdir = out / f"{year}-{str(MONTHS.index(month) + 1).zfill(2)}"
    outdir.mkdir()
    print('-' * 10)
    print(month, year)
    for file in files:
        new_name = file
        for month in MONTHS:
            new_name = new_name.replace(month, "")
        new_name = re.sub(r"\d\d\d\d", "", new_name)
        
        print(new_name)
       
        is_cover = "cover" in new_name.lower()
        pages = [int(x) for x in re.findall(r"\d*", new_name) if x] if not is_cover else [-1]
        print(pages)
        if not pages:
            continue
        img = Image.open(root / file)

        if img.width > img.height and len(pages) == 1:
            pages.append(pages[0] + 1)
        if len(pages) == 2:
            imgs = [
                img.crop((0, 0, img.width // 2, img.height)),
                img.crop((img.width // 2, 0, img.width, img.height))
            ]
        else:
            if pages[0] == -1:
                pages = [0]
            imgs = [img]
        for img, i in zip(imgs, pages):
            img.save(outdir / f"{i}.jpg")
                
    # break 
