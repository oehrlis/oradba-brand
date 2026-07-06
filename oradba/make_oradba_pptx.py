"""Build oradba.pptx - OraDBA presentation template from Accenture template base.

Replaces all Accenture branding with OraDBA:
- Colors: Accenture purple palette → OraDBA blue palette
- Fonts: Graphik → Open Sans
- Background images: Accenture purple gradients → OraDBA blue gradients
- Logo: Accenture wordmark → OraDBA logo PNG
- Theme name: Accenture 2025 → OraDBA
- Removes Accenture copyright text from notes

Usage: python3 make_oradba_pptx.py
Output: /tmp/oradba.pptx
"""

import os
import re
import shutil
import zipfile
import tempfile
from pathlib import Path

try:
    from PIL import Image, ImageDraw
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
    print("WARNING: Pillow not available — background images will not be regenerated")

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ACN_PPTX = Path(
    "/Users/stefan.oehrli/Library/CloudStorage"
    "/OneDrive-Accenture/70_talks/master-slides/_mandatory/slidemaster/template.pptx"
)
ORADBA_LOGO_PNG = Path(
    "/Users/stefan.oehrli/Repos/own/oehrlis/ai-toolkit"
    "/shared/brand/oradba/assets/logo/oradba-logo-192.png"
)
OUT_PPTX = Path("/tmp/oradba.pptx")
WORK_DIR = Path(tempfile.mkdtemp(prefix="oradba_pptx_"))

# ---------------------------------------------------------------------------
# Color mapping  (Accenture uppercase hex → OraDBA uppercase hex)
# ---------------------------------------------------------------------------
# Theme slot mapping:
#   dk1=000000 (black)          → keep
#   lt1=FFFFFF (white)          → keep
#   dk2=A100FF (Accenture purple) → 1E3446  OraDBA dark slate
#   lt2=460073 (deep purple)    → F0F5F8  OraDBA near white
#   accent1=7500C0 (mid purple) → 3D6B8A  OraDBA steel blue
#   accent2=C2A3FF (lavender)   → A8C8D8  OraDBA ice blue
#   accent3=E6DCFF (light lav.) → F0F5F8  OraDBA near white
#   accent4=FF50A0 (pink)       → EF6C00  OraDBA warning
#   accent5=224BFF (blue)       → 5082A0  OraDBA ring dark
#   accent6=05F2DB (aqua)       → 00885A  OraDBA success green
#   hlink=A100FF                → 3D6B8A
#   folHlink=7500C0             → 1E3446

COLOR_MAP = {
    # Accenture purple shades → OraDBA blues
    "A100FF": "3D6B8A",
    "A101FF": "3D6B8A",
    "9600FF": "3D6B8A",
    "9601FF": "3D6B8A",
    "9500FF": "3D6B8A",
    "8000FF": "3D6B8A",
    "7500C0": "3D6B8A",
    "7000C0": "3D6B8A",
    "6B00B8": "3D6B8A",
    # Deep purple → OraDBA dark
    "460073": "1E3446",
    "3D0066": "1E3446",
    "320055": "1E3446",
    "1E2846": "1E3446",
    # Light lavender → OraDBA ice / near white
    "C2A3FF": "A8C8D8",
    "E6DCFF": "F0F5F8",
    "F2EDFF": "F0F5F8",
    # Accenture blue → OraDBA ring dark
    "224BFF": "5082A0",
    "0041CC": "5082A0",
    # Accenture aqua → success green
    "05F2DB": "00885A",
    "00D4BF": "00885A",
    # Accenture pink → warning orange
    "FF50A0": "EF6C00",
    "E6007E": "EF6C00",
    # Accenture greys → blue-grey equivalents
    "818180": "7A9DB0",
    "969694": "7A9DB0",
    "CFCFCF": "C8D8E0",
    "D9D9D9": "D0DDE5",
    "F1F1EF": "F0F5F8",
    "EBEBEB": "EBF0F4",
}

# ---------------------------------------------------------------------------
# Font mapping  (Accenture → Open Sans)
# ---------------------------------------------------------------------------
FONT_MAP = {
    "Graphik-Semibold": "Open Sans SemiBold",
    "Graphik Semibold": "Open Sans SemiBold",
    "Graphik-Bold":     "Open Sans Bold",
    "Graphik Bold":     "Open Sans Bold",
    "Graphik Regular":  "Open Sans",
    "Graphik-Regular":  "Open Sans",
    "Graphik Light":    "Open Sans Light",
    "Graphik-Light":    "Open Sans Light",
    "Graphik":          "Open Sans",
}

# ---------------------------------------------------------------------------
# Background image generation
# ---------------------------------------------------------------------------
def make_gradient_landscape(w: int, h: int) -> "Image.Image":
    """OraDBA dark-to-steel radial gradient, landscape."""
    img = Image.new("RGB", (w, h), (30, 52, 70))
    draw = ImageDraw.Draw(img)
    # Simple linear gradient: dark top-left, steel bottom-right
    for x in range(w):
        for y in range(h):
            t = (x / w * 0.6 + y / h * 0.4)
            r = int(30 + t * (61 - 30))
            g = int(52 + t * (107 - 52))
            b = int(70 + t * (138 - 70))
            draw.point((x, y), fill=(r, g, b))
    # Add subtle highlight in upper-right
    for x in range(w):
        for y in range(h // 3):
            dist = ((x - w * 0.75) ** 2 + (y - h * 0.1) ** 2) ** 0.5
            if dist < w * 0.4:
                alpha = max(0.0, 1.0 - dist / (w * 0.4)) * 0.25
                px = img.getpixel((x, y))
                nr = int(px[0] + alpha * (100 - px[0]))
                ng = int(px[1] + alpha * (160 - px[1]))
                nb = int(px[2] + alpha * (200 - px[2]))
                img.putpixel((x, y), (nr, ng, nb))
    return img


def make_gradient_portrait(w: int, h: int) -> "Image.Image":
    """OraDBA gradient, portrait orientation."""
    img = Image.new("RGB", (w, h), (30, 52, 70))
    draw = ImageDraw.Draw(img)
    for x in range(w):
        for y in range(h):
            t = (x / w * 0.4 + y / h * 0.6)
            r = int(30 + t * (61 - 30))
            g = int(52 + t * (107 - 52))
            b = int(70 + t * (138 - 70))
            draw.point((x, y), fill=(r, g, b))
    # subtle upper-right highlight
    for x in range(w):
        for y in range(h // 4):
            dist = ((x - w * 0.8) ** 2 + (y - h * 0.05) ** 2) ** 0.5
            if dist < w * 0.6:
                alpha = max(0.0, 1.0 - dist / (w * 0.6)) * 0.20
                px = img.getpixel((x, y))
                nr = int(px[0] + alpha * (100 - px[0]))
                ng = int(px[1] + alpha * (160 - px[1]))
                nb = int(px[2] + alpha * (200 - px[2]))
                img.putpixel((x, y), (nr, ng, nb))
    return img


def make_logo_banner(w: int, h: int, logo_path: Path) -> "Image.Image":
    """Small OraDBA logo banner to replace the Accenture wordmark."""
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA")
        scale = min(h / logo.height, w / logo.width) * 0.85
        lw, lh = int(logo.width * scale), int(logo.height * scale)
        logo = logo.resize((lw, lh), Image.LANCZOS)
        x = (w - lw) // 2
        y = (h - lh) // 2
        img.paste(logo, (x, y), logo)
    return img


# ---------------------------------------------------------------------------
# XML text replacement helpers
# ---------------------------------------------------------------------------
def replace_colors_in_xml(content: str) -> str:
    """Replace color hex values inside val="..." attributes (case-insensitive input)."""
    def repl(m):
        hex_val = m.group(1).upper()
        new_val = COLOR_MAP.get(hex_val, hex_val)
        return f'val="{new_val}"'
    # Match val="XXXXXX" (6 hex chars)
    return re.sub(r'val="([0-9A-Fa-f]{6})"', repl, content)


def replace_fonts_in_xml(content: str) -> str:
    """Replace Graphik font references with Open Sans."""
    for old, new in FONT_MAP.items():
        # Handle typeface="Graphik..." and typeface='Graphik...'
        content = content.replace(f'typeface="{old}"', f'typeface="{new}"')
        content = content.replace(f"typeface='{old}'", f"typeface='{new}'")
        # Also handle panose/pitchFamily context
        content = content.replace(f'>{old}<', f'>{new}<')
    return content


def replace_theme_name(content: str) -> str:
    """Replace Accenture theme/scheme names with OraDBA."""
    content = content.replace('name="Accenture 2025"', 'name="OraDBA"')
    content = content.replace('name="Accenture"', 'name="OraDBA"')
    content = content.replace('name="GraphikReg-GraphikSemiB"', 'name="OpenSans"')
    content = content.replace(
        '<thm15:themeFamily',
        '<!-- themeFamily removed --><thm15:themeFamily',
    )
    return content


def clean_accenture_text(content: str) -> str:
    """Remove Accenture copyright / confidentiality text from notes XML."""
    patterns = [
        r'Accenture Confidential[^\<]*',
        r'© \d{4} Accenture[^\<]*',
        r'Copyright © \d{4} Accenture[^\<]*',
        r'All Rights Reserved\.[^\<]*Accenture[^\<]*',
    ]
    for pattern in patterns:
        content = re.sub(pattern, '', content, flags=re.IGNORECASE)
    return content


def process_xml(content: str, filepath: str) -> str:
    """Apply all XML transformations."""
    content = replace_colors_in_xml(content)
    content = replace_fonts_in_xml(content)
    if "theme" in filepath.lower():
        content = replace_theme_name(content)
    if "notes" in filepath.lower() or "slide" in filepath.lower():
        content = clean_accenture_text(content)
    return content


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print(f"Work dir: {WORK_DIR}")
    print(f"Source:   {ACN_PPTX}")
    print(f"Output:   {OUT_PPTX}")

    # 1. Unzip template
    with zipfile.ZipFile(ACN_PPTX, "r") as z:
        z.extractall(WORK_DIR)

    media_dir = WORK_DIR / "ppt" / "media"

    # 2. Replace background images if Pillow is available
    if HAS_PIL:
        print("Generating OraDBA gradient background images...")

        # image1.png: landscape gradient (2002x1125)
        img1 = make_gradient_landscape(2002, 1125)
        img1.save(media_dir / "image1.png", "PNG", optimize=True)
        print("  image1.png (2002x1125 landscape) replaced")

        # image3.png: portrait gradient (1125x1999)
        img3 = make_gradient_portrait(1125, 1999)
        img3.save(media_dir / "image3.png", "PNG", optimize=True)
        print("  image3.png (1125x1999 portrait) replaced")

        # image7.png: portrait gradient (1126x2000)
        img7 = make_gradient_portrait(1126, 2000)
        img7.save(media_dir / "image7.png", "PNG", optimize=True)
        print("  image7.png (1126x2000 portrait) replaced")

        # image2.png: Accenture wordmark → OraDBA square logo (192×192)
        # Use square logo directly so the 180×180pt XML container shows no distortion
        if ORADBA_LOGO_PNG.exists():
            logo_sq = Image.open(ORADBA_LOGO_PNG).convert("RGBA")
            logo_sq.save(media_dir / "image2.png", "PNG", optimize=True)
            print(f"  image2.png ({logo_sq.size} square logo) replaced")
        else:
            logo_banner = make_logo_banner(204, 54, ORADBA_LOGO_PNG)
            logo_banner.save(media_dir / "image2.png", "PNG", optimize=True)
            print("  image2.png (fallback banner) replaced")

        # image4.png: globe icon (256x256) → keep (generic, useful)
        print("  image4.png (globe icon) kept")

        # image5.png: Bluesky logo → keep (social media slide)
        print("  image5.png (Bluesky logo) kept")

        # image6.png: X (Twitter) logo → keep (social media slide)
        print("  image6.png (X logo) kept")

        # Add OraDBA logo as a new image (image8.png) for use in slides
        if ORADBA_LOGO_PNG.exists():
            logo_hi = Image.open(ORADBA_LOGO_PNG).convert("RGBA")
            logo_hi.save(media_dir / "image8.png", "PNG", optimize=True)
            print("  image8.png (OraDBA 192px logo) added")
    else:
        print("SKIP: Pillow not available, background images not replaced")

    # 2b. Patch cover layout (slideLayout1): resize logo to 180×180pt, top-right
    # Original Accenture wordmark was 97×26pt (cx=1243822, cy=328510 EMU)
    # OraDBA logo is square — 180pt = 2286000 EMU, positioned top-right with 30pt margin
    cover_layout = WORK_DIR / "ppt" / "slideLayouts" / "slideLayout1.xml"
    if cover_layout.exists():
        lay_xml = cover_layout.read_text(encoding="utf-8")
        EMU_LOGO = 2286000  # 180pt
        EMU_X    = 9525000  # 750pt (960-180-30)
        EMU_Y    =  317500  # 25pt
        lay_xml = lay_xml.replace('cx="1243822"', f'cx="{EMU_LOGO}"')
        lay_xml = lay_xml.replace('cy="328510"',  f'cy="{EMU_LOGO}"')
        lay_xml = lay_xml.replace('x="1171951"',  f'x="{EMU_X}"')
        lay_xml = lay_xml.replace('y="557588"',   f'y="{EMU_Y}"')
        cover_layout.write_text(lay_xml, encoding="utf-8")
        print("  slideLayout1.xml: cover logo resized to 180×180pt (top-right)")

    # 3. Process all XML files
    print("Processing XML files (colors, fonts, names)...")
    xml_count = 0
    for path in WORK_DIR.rglob("*.xml"):
        try:
            content = path.read_text(encoding="utf-8")
            new_content = process_xml(content, str(path))
            if new_content != content:
                path.write_text(new_content, encoding="utf-8")
                xml_count += 1
        except Exception as e:
            print(f"  WARNING: could not process {path}: {e}")
    print(f"  {xml_count} XML files updated")

    # Also process .rels files (they can contain references)
    for path in WORK_DIR.rglob("*.rels"):
        try:
            content = path.read_text(encoding="utf-8")
            new_content = replace_colors_in_xml(content)
            if new_content != content:
                path.write_text(new_content, encoding="utf-8")
        except Exception as e:
            print(f"  WARNING: could not process {path}: {e}")

    # 4. Repack to PPTX
    print(f"Repacking to {OUT_PPTX}...")
    if OUT_PPTX.exists():
        OUT_PPTX.unlink()

    with zipfile.ZipFile(OUT_PPTX, "w", zipfile.ZIP_DEFLATED) as zout:
        for path in sorted(WORK_DIR.rglob("*")):
            if path.is_file():
                arcname = str(path.relative_to(WORK_DIR))
                zout.write(path, arcname)

    size_kb = OUT_PPTX.stat().st_size // 1024
    print(f"Done: {OUT_PPTX} ({size_kb} KB)")

    # 5. Cleanup
    shutil.rmtree(WORK_DIR)
    print("Work dir cleaned up")


if __name__ == "__main__":
    main()
