#!/usr/bin/env python3
"""Prepare web-optimised images for the SYNTH DISTRICT site.

Source artwork lives outside the repo (downloads/, attachments/).
Everything written here is small enough to serve from GitHub Pages.
"""
import json
import os
from PIL import Image, ImageCms

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # build/synth-district
WS = os.path.dirname(os.path.dirname(ROOT))                          # /workspace
OUT = os.path.join(ROOT, "assets")

SRC = {
    "hero":        f"{WS}/downloads/synth-district/nexus-prime-master-16x9.png",
    "w01d":        f"{WS}/downloads/cyberpunk/pack01_v2/02_Rainy_Neon_Seoul_Desktop_16x9_3840x2160.jpg",
    "w01m":        f"{WS}/downloads/cyberpunk/pack01_v2/01_Rainy_Neon_Seoul_Mobile_9x16_2160x3840.jpg",
    "w01w":        f"{WS}/downloads/cyberpunk/pack01_v2/03_Rainy_Neon_Seoul_Ultrawide_21x9_5120x2160.jpg",
    "w02d":        f"{WS}/downloads/cyberpunk/pack02/02_Neon_Harbor_Busan_Desktop_16x9_3840x2160.jpg",
    "w02m":        f"{WS}/downloads/cyberpunk/pack02/01_Neon_Harbor_Busan_Mobile_9x16_2160x3840.jpg",
    "w02w":        f"{WS}/downloads/cyberpunk/pack02/03_Neon_Harbor_Busan_Ultrawide_21x9_5120x2160.jpg",
    "w03d":        f"{WS}/downloads/cyberpunk/pack03/02_Neo_Hanok_District_Desktop_16x9_3840x2160.jpg",
    "w03m":        f"{WS}/downloads/cyberpunk/pack03/01_Neo_Hanok_District_Mobile_9x16_2160x3840.jpg",
    "w03w":        f"{WS}/downloads/cyberpunk/pack03/03_Neo_Hanok_District_Ultrawide_21x9_5120x2160.jpg",
    "w04d":        f"{WS}/downloads/cyberpunk/pack04/02_Neon_Underground_Seoul_Desktop_16x9_3840x2160.jpg",
    "w04m":        f"{WS}/downloads/cyberpunk/pack04/01_Neon_Underground_Seoul_Mobile_9x16_2160x3840.jpg",
    "w04w":        f"{WS}/downloads/cyberpunk/pack04/03_Neon_Underground_Seoul_Ultrawide_21x9_5120x2160.jpg",
    "w05d":        f"{WS}/downloads/cyberpunk/pack05/02_Cyber_Jeju_Desktop_16x9_3840x2160.jpg",
    "w05m":        f"{WS}/downloads/cyberpunk/pack05/01_Cyber_Jeju_Mobile_9x16_2160x3840.jpg",
    "w05w":        f"{WS}/downloads/cyberpunk/pack05/03_Cyber_Jeju_Ultrawide_21x9_5120x2160.jpg",
    "free":        f"{WS}/downloads/cyberpunk/vol0/SYNTH_DISTRICT_Free_Vol0_1440x2560.jpg",
    "bundle":      f"{WS}/downloads/cyberpunk/bundle-vol1-cover.jpg",
    "n01":         f"{WS}/downloads/synth-district/nexus-prime-master-16x9.png",
    "n02":         f"{WS}/attachments/2026-12-12/11581-dc73638ee3c04b199c6226025480b10e.jpg",
    "n03":         f"{WS}/attachments/2026-12-12/11582-2881dc65e91947c7b2251b3cfe910044.jpg",
    "logo":        f"{WS}/downloads/cyberpunk/logo-synthdistrict.png",
}

SRGB = ImageCms.createProfile("sRGB")


def load(path):
    im = Image.open(path)
    icc = im.info.get("icc_profile")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(__import__("io").BytesIO(icc))
            im = ImageCms.profileToProfile(im, src, SRGB, outputMode="RGB")
        except Exception:
            im = im.convert("RGB")
    else:
        im = im.convert("RGB")
    return im


def save(im, rel, width, quality=80):
    w, h = im.size
    if w > width:
        im = im.resize((width, round(h * width / w)), Image.LANCZOS)
    dest = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    im.save(dest, "JPEG", quality=quality, optimize=True, progressive=True, subsampling="4:2:0")
    return rel, im.size, os.path.getsize(dest)


manifest = []
jobs = [
    # hero (16:9) — big and small
    ("hero",       "img/hero-nexus.jpg",    1920, 82),
    ("hero",       "img/hero-nexus-sm.jpg", 1100, 80),
    # nexus teasers
    ("n01",        "img/nexus/01-twin-spire.jpg",       1600, 86),
    ("n02",        "img/nexus/02-inverted-pyramid.jpg", 1600, 86),
    ("n03",        "img/nexus/03-cyber-tree.jpg",       1600, 86),
    # free sample + bundle cover
    ("free",       "img/vol0-free.jpg",     760,  82),
    ("bundle",     "img/bundle-vol1-cover.jpg", 1240, 84),
]
for i in range(1, 6):
    jobs += [
        (f"w{i:02d}d", f"img/works/{i:02d}-desktop.jpg", 1600, 82),
        (f"w{i:02d}m", f"img/works/{i:02d}-phone.jpg",    900, 82),
        (f"w{i:02d}w", f"img/works/{i:02d}-wide.jpg",    1600, 82),
    ]

for key, rel, width, q in jobs:
    rel, size, nbytes = save(load(SRC[key]), rel, width, q)
    manifest.append({"src": key, "out": rel, "size": size, "bytes": nbytes})

# emblem / favicons from the neon roundel logo
logo = load(SRC["logo"])
for name, px in (("emblem-192.png", 192), ("emblem-512.png", 512), ("emblem-64.png", 64)):
    im = logo.resize((px, px), Image.LANCZOS)
    dest = os.path.join(OUT, "img", name)
    im.save(dest, "PNG", optimize=True)
    manifest.append({"src": "logo", "out": f"img/{name}", "size": im.size,
                     "bytes": os.path.getsize(dest)})

print(json.dumps(manifest, indent=1))
print("total KB:", sum(m["bytes"] for m in manifest) // 1024)
