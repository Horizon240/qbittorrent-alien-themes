import glob
import os
import re
import shutil
import subprocess
import PySide6

# 1. Locate PySide6 rcc.exe
rcc = glob.glob(os.path.join(os.path.dirname(PySide6.__file__), "**", "rcc.exe"), recursive=True)[0]

# 2. Create the 3 watermark SVGs cleanly
os.makedirs("source/icons", exist_ok=True)

nostromo_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="820" height="260" viewBox="0 0 600 190">
  <g fill="none" stroke="{color}" stroke-opacity="0.22" stroke-width="2">
    <path d="M 24 10 L 576 10 L 590 24 L 590 166 L 576 180 L 24 180 L 10 166 L 10 24 Z"/>
    <line x1="20" y1="128" x2="580" y2="128" stroke-dasharray="6 4"/>
    <polygon points="210,36 248,36 276,92 300,48 324,92 352,36 390,36 342,112 318,112 300,78 282,112 258,112"/>
    <polygon points="184,46 202,46 234,100 216,100"/>
    <polygon points="416,46 398,46 366,100 384,100"/>
  </g>
  <g fill="{color}" fill-opacity="0.25" font-family="Consolas, 'Courier New', monospace" text-anchor="middle">
    <text x="300" y="150" font-size="18" font-weight="bold" letter-spacing="6">USCSS NOSTROMO</text>
    <text x="300" y="169" font-size="11" letter-spacing="4">{subtitle}</text>
  </g>
</svg>
"""

sevastopol_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="820" height="260" viewBox="0 0 600 190">
  <g fill="none" stroke="#92C9B1" stroke-opacity="0.22" stroke-width="2.5">
    <rect x="14" y="12" width="572" height="166"/>
    <line x1="24" y1="126" x2="576" y2="126"/>
    <polygon points="270,32 336,32 326,50 282,50 276,64 330,64 316,108 254,108 264,90 306,90 312,78 258,78"/>
  </g>
  <g fill="#92C9B1" fill-opacity="0.25" font-family="Consolas, 'Courier New', monospace" text-anchor="middle">
    <text x="300" y="149" font-size="18" font-weight="bold" letter-spacing="6">SEVASTOPOL LINK</text>
    <text x="300" y="168" font-size="11" letter-spacing="4">SEEGSON APOLLO CORE // WORKING JOE OS</text>
  </g>
</svg>
"""

with open("source/icons/nostromo-watermark.svg", "w", encoding="utf-8") as f:
    f.write(nostromo_svg.format(color="#5CFF5C", subtitle="WEYLAND-YUTANI CORP // MU-TH-UR 6000"))

with open("source/icons/nostromo-amber-watermark.svg", "w", encoding="utf-8") as f:
    f.write(nostromo_svg.format(color="#FFB000", subtitle="EMERGENCY OVERRIDE // REG 180924609"))

with open("source/icons/sevastopol-watermark.svg", "w", encoding="utf-8") as f:
    f.write(sevastopol_svg)

# 3. Register watermark SVGs with aliases in resources.qrc (if not already present)
with open("source/resources.qrc", "r", encoding="utf-8") as f:
    qrc = f.read()

entries = [
    '    <file alias="icons/nostromo-watermark.svg">icons/nostromo-watermark.svg</file>',
    '    <file alias="icons/nostromo-amber-watermark.svg">icons/nostromo-amber-watermark.svg</file>',
    '    <file alias="icons/sevastopol-watermark.svg">icons/sevastopol-watermark.svg</file>',
]
for entry in entries:
    if entry not in qrc:
        qrc = qrc.replace("  </qresource>", f"{entry}\n  </qresource>")

with open("source/resources.qrc", "w", encoding="utf-8") as f:
    f.write(qrc)

# 4. Append watermark QSS rule & compile each .qbtheme
themes = {
    "nostromo": ("#5CFF5C", "nostromo-watermark.svg"),
    "nostromo-amber": ("#FFB000", "nostromo-amber-watermark.svg"),
    "sevastopol": ("#92C9B1", "sevastopol-watermark.svg"),
}

os.makedirs("themes", exist_ok=True)

for name, (accent, wm_file) in themes.items():
    qss_path = f"source/{name}.qss"
    with open(qss_path, "r", encoding="utf-8") as f:
        qss = f.read()

    # Remove any previous watermark block if re-running build.py
    qss = re.sub(r"\n/\* Centered Terminal Watermark \*/[\s\S]*$", "", qss)

    watermark_css = f"""
/* Centered Terminal Watermark */
TransferListWidget {{
    background-image: url(:/icons/{wm_file});
    background-repeat: no-repeat;
    background-position: center 72%;
}}
"""
    with open(qss_path, "w", encoding="utf-8") as f:
        f.write(qss.rstrip() + "\n" + watermark_css)

    # Tint standard UI icons without touching the *-watermark.svg files
    for icon_file in glob.glob("source/icons/*.svg"):
        if icon_file.endswith("-watermark.svg"):
            continue
        with open(icon_file, "r", encoding="utf-8") as f:
            svg_data = f.read()
        svg_data = re.sub(
            r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}|rgb\([^)]+\)|white|black|currentColor',
            accent,
            svg_data,
        )
        with open(icon_file, "w", encoding="utf-8") as f:
            f.write(svg_data)

    shutil.copy(qss_path, "source/stylesheet.qss")
    subprocess.run([rcc, "-binary", "resources.qrc", "-o", f"../themes/{name}.qbtheme"], cwd="source", check=True)
    os.remove("source/stylesheet.qss")
    print(f"Built themes/{name}.qbtheme")

print("All 3 themes compiled successfully!")