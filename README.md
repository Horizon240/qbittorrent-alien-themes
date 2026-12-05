# qBittorrent *Alien* Terminal Themes (USCSS *Nostromo* & Sevastopol Link)

A collection of three cassette-futurism CRT terminal themes for **qBittorrent (v4.6+ / v5.x)** inspired by Weyland-Yutani's **MU-TH-UR 6000** mainframe (*Alien*, 1979) and Seegson's **APOLLO / Sevastopol Link** terminals (*Alien: Isolation*).

## Included Themes

### 1. USCSS *Nostromo* — MU-TH-UR 6000 Green (`nostromo.qbtheme`)
Classic void-black background, phosphor emerald text, amber telemetry headers, and horizontal CRT scanlines.
![Nostromo Green Preview](screenshots/nostromo.png)

### 2. USCSS *Nostromo* — Emergency Amber Override (`nostromo-amber.qbtheme`)
Deep scorched black, high-contrast amber phosphor, cream-gold highlights, and crimson emergency trim.
![Nostromo Amber Preview](screenshots/nostromo-amber.png)

### 3. Sevastopol Link — Seegson APOLLO Terminal (`sevastopol.qbtheme`)
Degraded slate-charcoal screen, Seegson seafoam-mint phosphor, coral-orange headers, and inverted cursor blocks.
![Sevastopol Link Preview](screenshots/sevastopol.png)

---

## Installation

1. Go to the **[Releases](https://github.com/Horizon240/qbittorrent-alien-themes/releases)** page and download your preferred `.qbtheme` file (`nostromo.qbtheme`, `nostromo-amber.qbtheme`, or `sevastopol.qbtheme`).
2. Open **qBittorrent** and navigate to **Tools → Options → Behavior → Interface**.
3. Check **Use custom UI Theme** and browse to the downloaded `.qbtheme` file.
4. Click **Apply / OK**, then **fully exit qBittorrent (`Ctrl + Q`)** and relaunch it.

---

## Building from Source

If you want to customize the colors or rebuild a `.qbtheme` binary from `source/`:

1. Copy your chosen `.qss` stylesheet (e.g., `nostromo.qss`) and rename it to `source/stylesheet.qss` (as referenced by `resources.qrc`).
2. *(Optional)* Recolor the SVG toolbar icons in `source/icons/` to match your theme's primary accent color (`#5CFF5C` for Nostromo Green, `#FFB000` for Nostromo Amber, or `#92C9B1` for Sevastopol Link):
   ```bash
   python -c "import glob, re; [open(f, 'w').write(re.sub(r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}|white|black|currentColor', '#5CFF5C', open(f).read())) for f in glob.glob('source/icons/*.svg')]"

3. Compile the `.qbtheme` file using Qt's Resource Compiler (`rcc` or Python `PySide6`):
   * **Linux / macOS (with Qt tools in PATH):**
     ```bash
     cd source
     rcc -binary resources.qrc -o ../themes/custom-alien.qbtheme
     ```
   * **Windows (via Python `PySide6`):**
     ```cmd
     cd source
     python -c "import os, glob, subprocess, PySide6; rcc = glob.glob(os.path.join(os.path.dirname(PySide6.__file__), '**', 'rcc.exe'), recursive=True)[0]; subprocess.run([rcc, '-binary', 'resources.qrc', '-o', r'..\themes\custom-alien.qbtheme'], check=True)"
     ```