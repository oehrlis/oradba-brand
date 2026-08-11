"""OraDBA brand color palette — for use with Pillow, matplotlib, and Python image scripts.
Source: ai-toolkit/shared/brand/oradba/assets/colors/oradba-palette.py
Derived from oradba-rss-logo.png pixel analysis.
"""

ORADBA_PALETTE = {
    # Core brand
    "bg_dark":      "#1E3446",
    "bg_mid":       "#3D6B8A",
    "ice_light":    "#A8C8D8",
    "white":        "#F0F5F8",
    # Dark mode surfaces
    "surface_dark": "#1A2D3F",
    "surface_mid":  "#16263A",
    # Cylinder ring tones
    "ring_light":   "#82AAC3",
    "ring_mid":     "#6496B4",
    "ring_dark":    "#5082A0",
    # Semantic (non-brand, compatible)
    "success":      "#00885A",
    "warning":      "#EF6C00",
    "critical":     "#C62828",
    "muted":        "#A0B9C8",
}

# RGB tuples (r, g, b) for Pillow / ImageDraw
ORADBA_RGB = {
    k: tuple(int(v.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    for k, v in ORADBA_PALETTE.items()
}

# matplotlib-ready list (normalized 0-1 floats)
ORADBA_MPL = {
    k: tuple(c / 255 for c in rgb)
    for k, rgb in ORADBA_RGB.items()
}


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert #RRGGBB string to (r, g, b) tuple."""
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert (r, g, b) to #RRGGBB string."""
    return f"#{r:02X}{g:02X}{b:02X}"
