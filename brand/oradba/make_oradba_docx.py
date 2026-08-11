"""Build oradba.docx - clean OraDBA reference.docx from Pandoc default.

Start from `pandoc --print-default-data-file reference.docx`, then apply:
- OraDBA color scheme (theme1.xml)
- Open Sans fonts (theme + styles)
- OraDBA heading colors
- Hyperlink color
- VerbatimChar (code) style
- Header: OraDBA logo (right-aligned)
- Footer: oradba.ch | Page N / M (right-aligned)

Usage: python3 make_oradba_docx.py
Output: /tmp/oradba.docx
"""

import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ORADBA_LOGO = Path(
    "/Users/stefan.oehrli/Repos/own/oehrlis/ai-toolkit"
    "/shared/brand/oradba/assets/logo/oradba-logo-64.png"
)
OUT_DOCX = Path("/tmp/oradba.docx")
SCRATCH   = Path(tempfile.mkdtemp(prefix="oradba_docx_"))

# ---------------------------------------------------------------------------
# OraDBA palette (uppercase hex, no #)
# ---------------------------------------------------------------------------
C_DARK    = "1E3446"   # dark slate  — headings H1, H2
C_STEEL   = "3D6B8A"   # steel blue  — H3-H6, links, borders
C_ICE     = "A8C8D8"   # ice blue    — accent
C_WHITE   = "F0F5F8"   # near white  — surfaces
C_SURFACE = "1A2D3F"   # dark surface
C_SUCCESS = "00885A"
C_WARNING = "EF6C00"
C_MUTED   = "A0B9C8"

# ---------------------------------------------------------------------------
# Theme XML: replaces Pandoc default Office theme with OraDBA
# ---------------------------------------------------------------------------
THEME_XML = """\
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="OraDBA">
  <a:themeElements>
    <a:clrScheme name="OraDBA">
      <a:dk1><a:srgbClr val="000000"/></a:dk1>
      <a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="{C_DARK}"/></a:dk2>
      <a:lt2><a:srgbClr val="{C_WHITE}"/></a:lt2>
      <a:accent1><a:srgbClr val="{C_STEEL}"/></a:accent1>
      <a:accent2><a:srgbClr val="{C_ICE}"/></a:accent2>
      <a:accent3><a:srgbClr val="{C_SUCCESS}"/></a:accent3>
      <a:accent4><a:srgbClr val="{C_WARNING}"/></a:accent4>
      <a:accent5><a:srgbClr val="5082A0"/></a:accent5>
      <a:accent6><a:srgbClr val="{C_MUTED}"/></a:accent6>
      <a:hlink><a:srgbClr val="{C_STEEL}"/></a:hlink>
      <a:folHlink><a:srgbClr val="{C_DARK}"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="OraDBA">
      <a:majorFont>
        <a:latin typeface="Open Sans SemiBold"/>
        <a:ea typeface=""/>
        <a:cs typeface=""/>
      </a:majorFont>
      <a:minorFont>
        <a:latin typeface="Open Sans"/>
        <a:ea typeface=""/>
        <a:cs typeface=""/>
      </a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="Office">
      <a:fillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:gradFill rotWithShape="1">
          <a:gsLst>
            <a:gs pos="0">
              <a:schemeClr val="phClr"><a:lumMod val="110000"/><a:satMod val="105000"/><a:tint val="67000"/></a:schemeClr>
            </a:gs>
            <a:gs pos="100000">
              <a:schemeClr val="phClr"><a:lumMod val="105000"/><a:satMod val="109000"/><a:tint val="81000"/></a:schemeClr>
            </a:gs>
          </a:gsLst>
          <a:lin ang="5400000" scaled="0"/>
        </a:gradFill>
        <a:gradFill rotWithShape="1">
          <a:gsLst>
            <a:gs pos="0">
              <a:schemeClr val="phClr"><a:satMod val="103000"/><a:lumMod val="102000"/><a:tint val="94000"/></a:schemeClr>
            </a:gs>
            <a:gs pos="100000">
              <a:schemeClr val="phClr"><a:lumMod val="99000"/><a:satMod val="120000"/><a:shade val="78000"/></a:schemeClr>
            </a:gs>
          </a:gsLst>
          <a:lin ang="5400000" scaled="0"/>
        </a:gradFill>
      </a:fillStyleLst>
      <a:lnStyleLst>
        <a:ln w="6350" cap="flat" cmpd="sng" algn="ctr">
          <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
          <a:prstDash val="solid"/><a:miter lim="800000"/>
        </a:ln>
        <a:ln w="12700" cap="flat" cmpd="sng" algn="ctr">
          <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
          <a:prstDash val="solid"/><a:miter lim="800000"/>
        </a:ln>
        <a:ln w="19050" cap="flat" cmpd="sng" algn="ctr">
          <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
          <a:prstDash val="solid"/><a:miter lim="800000"/>
        </a:ln>
      </a:lnStyleLst>
      <a:effectStyleLst>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle>
          <a:effectLst>
            <a:outerShdw blurRad="57150" dist="19050" dir="5400000" algn="ctr" rotWithShape="0">
              <a:srgbClr val="000000"><a:alpha val="63000"/></a:srgbClr>
            </a:outerShdw>
          </a:effectLst>
        </a:effectStyle>
      </a:effectStyleLst>
      <a:bgFillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"><a:tint val="95000"/><a:satMod val="170000"/></a:schemeClr></a:solidFill>
        <a:gradFill rotWithShape="1">
          <a:gsLst>
            <a:gs pos="0"><a:schemeClr val="phClr"><a:tint val="93000"/><a:satMod val="150000"/></a:schemeClr></a:gs>
            <a:gs pos="100000"><a:schemeClr val="phClr"><a:shade val="63000"/><a:satMod val="120000"/></a:schemeClr></a:gs>
          </a:gsLst>
          <a:lin ang="5400000" scaled="0"/>
        </a:gradFill>
      </a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>
""".format(
    C_DARK=C_DARK, C_WHITE=C_WHITE, C_STEEL=C_STEEL, C_ICE=C_ICE,
    C_SUCCESS=C_SUCCESS, C_WARNING=C_WARNING, C_MUTED=C_MUTED,
)

# ---------------------------------------------------------------------------
# Header XML: logo right-aligned (logo image = rId1 in header1.xml.rels)
# EMU: 457200 = 0.5 inch (square logo)
# ---------------------------------------------------------------------------
HEADER_XML = """\
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
       xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
       xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
  <w:p>
    <w:pPr>
      <w:pStyle w:val="Header"/>
      <w:jc w:val="right"/>
    </w:pPr>
    <w:r>
      <w:drawing>
        <wp:inline distT="0" distB="0" distL="114300" distR="0">
          <wp:extent cx="457200" cy="457200"/>
          <wp:effectExtent l="0" t="0" r="0" b="0"/>
          <wp:docPr id="1" name="OraDBA Logo" descr="OraDBA Logo"/>
          <wp:cNvGraphicFramePr>
            <a:graphicFrameLocks noChangeAspect="1"/>
          </wp:cNvGraphicFramePr>
          <a:graphic>
            <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
              <pic:pic>
                <pic:nvPicPr>
                  <pic:cNvPr id="1" name="OraDBA Logo"/>
                  <pic:cNvPicPr>
                    <a:picLocks noChangeAspect="1" noChangeArrowheads="1"/>
                  </pic:cNvPicPr>
                </pic:nvPicPr>
                <pic:blipFill>
                  <a:blip r:embed="rId1"/>
                  <a:stretch><a:fillRect/></a:stretch>
                </pic:blipFill>
                <pic:spPr bwMode="auto">
                  <a:xfrm><a:off x="0" y="0"/><a:ext cx="457200" cy="457200"/></a:xfrm>
                  <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                  <a:noFill/>
                  <a:ln><a:noFill/></a:ln>
                </pic:spPr>
              </pic:pic>
            </a:graphicData>
          </a:graphic>
        </wp:inline>
      </w:drawing>
    </w:r>
  </w:p>
</w:hdr>
"""

HEADER_RELS_XML = """\
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1"
    Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
    Target="media/image1.png"/>
</Relationships>
"""

# ---------------------------------------------------------------------------
# Footer XML: oradba.ch | Page N
# ---------------------------------------------------------------------------
FOOTER_XML = """\
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr>
      <w:pStyle w:val="Footer"/>
      <w:jc w:val="right"/>
    </w:pPr>
    <w:r>
      <w:rPr>
        <w:color w:val="{C_STEEL}"/>
        <w:sz w:val="16"/>
        <w:szCs w:val="16"/>
      </w:rPr>
      <w:t xml:space="preserve">oradba.ch</w:t>
    </w:r>
    <w:r>
      <w:rPr>
        <w:color w:val="{C_MUTED}"/>
        <w:sz w:val="16"/>
        <w:szCs w:val="16"/>
      </w:rPr>
      <w:t xml:space="preserve">  |  </w:t>
    </w:r>
    <w:r>
      <w:rPr><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:fldChar w:fldCharType="begin"/>
    </w:r>
    <w:r>
      <w:rPr><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:instrText xml:space="preserve"> PAGE </w:instrText>
    </w:r>
    <w:r>
      <w:rPr><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:fldChar w:fldCharType="end"/>
    </w:r>
  </w:p>
</w:ftr>
""".format(C_STEEL=C_STEEL, C_MUTED=C_MUTED)

# ---------------------------------------------------------------------------
# Style patches applied to styles.xml
# ---------------------------------------------------------------------------
# Each entry: (description, old_fragment, new_fragment)
# Use patterns that uniquely identify the style block to patch.

def patch_styles(styles_xml: str) -> str:
    """Apply OraDBA font and color patches to styles.xml."""

    # 1. Replace Office default theme fonts with Open Sans throughout
    #    Aptos Display → Open Sans SemiBold, Aptos → Open Sans
    styles_xml = styles_xml.replace(
        'w:asciiTheme="majorHAnsi"', 'w:ascii="Open Sans SemiBold" w:asciiTheme="majorHAnsi"'
    )
    styles_xml = styles_xml.replace(
        'w:hAnsiTheme="majorHAnsi"', 'w:hAnsi="Open Sans SemiBold" w:hAnsiTheme="majorHAnsi"'
    )
    styles_xml = styles_xml.replace(
        'w:asciiTheme="minorHAnsi"', 'w:ascii="Open Sans" w:asciiTheme="minorHAnsi"'
    )
    styles_xml = styles_xml.replace(
        'w:hAnsiTheme="minorHAnsi"', 'w:hAnsi="Open Sans" w:hAnsiTheme="minorHAnsi"'
    )

    # 2. Replace Office blue heading color (0F4761 / accent1 shade) with OraDBA dark
    #    Heading1+2: C_DARK, Heading3-9: C_STEEL
    def patch_heading_color(xml: str, h_num: int, color: str) -> str:
        pattern = rf'(w:styleId="Heading{h_num}".{{0,800}}?<w:color[^/]*/?>)'
        def repl(m):
            block = m.group(1)
            block = re.sub(
                r'<w:color[^/]*/>',
                f'<w:color w:val="{color}"/>',
                block
            )
            return block
        return re.sub(pattern, repl, xml, flags=re.S)

    for i in [1, 2]:
        styles_xml = patch_heading_color(styles_xml, i, C_DARK)
    for i in [3, 4, 5, 6]:
        styles_xml = patch_heading_color(styles_xml, i, C_STEEL)
    for i in [7, 8, 9]:
        styles_xml = patch_heading_color(styles_xml, i, C_MUTED)

    # 3. Hyperlink style: Office red → OraDBA steel blue
    styles_xml = re.sub(
        r'(w:styleId="Hyperlink".{0,400}?<w:color[^/]*/>)',
        lambda m: re.sub(
            r'<w:color[^/]*/>',
            f'<w:color w:val="{C_STEEL}"/>',
            m.group(1)
        ),
        styles_xml, flags=re.S
    )

    # 4. VerbatimChar (inline code): add background color note via shading
    #    We set font to Courier New and color to C_DARK
    styles_xml = re.sub(
        r'(w:styleId="VerbatimChar".{0,400}?)(</w:rPr>)',
        lambda m: m.group(1)
            + f'<w:color w:val="{C_DARK}"/>'
            + m.group(2),
        styles_xml, flags=re.S
    )

    # 5. Remove any explicit blue/navy Office color values that weren't caught above
    OLD_COLORS = ["0E2841", "156082", "0F4761", "1F3864", "243F60", "0070C0"]
    for old in OLD_COLORS:
        styles_xml = styles_xml.replace(f'w:val="{old}"', f'w:val="{C_DARK}"')
        styles_xml = styles_xml.replace(f'w:val="{old.lower()}"', f'w:val="{C_DARK}"')

    # 6. Title: right-align for title page look.
    # Do NOT add pageBreakBefore here — Subtitle/Author/Date inherit from Title,
    # so pageBreakBefore would cascade and put each on its own page.
    # Instead, Heading1 gets pageBreakBefore (step 8) to start content on page 2.
    styles_xml = re.sub(
        r'(w:styleId="Title".{0,800}?)<w:jc w:val="center"\s*/>',
        lambda m: m.group(1) + '<w:jc w:val="right"/>',
        styles_xml, flags=re.S
    )

    # 7. Subtitle, Author, Date: right-align to match title page
    for sid in ("Subtitle", "Author", "Date"):
        # Add pPr with right-align if no pPr exists, or inject into existing pPr
        if re.search(rf'w:styleId="{sid}".{{0,400}}?<w:pPr>', styles_xml, re.S):
            styles_xml = re.sub(
                rf'(w:styleId="{sid}".{{0,400}}?<w:pPr>)',
                lambda m: m.group(1) + '<w:jc w:val="right"/>',
                styles_xml, flags=re.S
            )
        else:
            styles_xml = re.sub(
                rf'(w:styleId="{sid}".{{0,400}}?)(<w:rPr>)',
                lambda m: m.group(1) + '<w:pPr><w:jc w:val="right"/></w:pPr>' + m.group(2),
                styles_xml, flags=re.S
            )

    # 8. Heading1: add pageBreakBefore so each major section starts on a new page.
    # This also creates a natural title page: Title/Subtitle/Author/Date on page 1,
    # first Heading 1 forces content to start on page 2.
    styles_xml = re.sub(
        r'(w:styleId="Heading1".{0,600}?<w:pPr>)',
        lambda m: m.group(1) + '<w:pageBreakBefore/>',
        styles_xml, flags=re.S
    )

    return styles_xml


# ---------------------------------------------------------------------------
# Patch document.xml: insert header/footer references into sectPr
# ---------------------------------------------------------------------------
def patch_document(doc_xml: str) -> str:
    """Add header/footer references to the section properties; fix table XML."""
    ns_r = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    hdr_ref = (
        f'<w:headerReference w:type="default" r:id="rId2"/>'
        f'<w:footerReference w:type="default" r:id="rId3"/>'
    )
    # Inject header/footer into sectPr (there is exactly one in Pandoc default)
    doc_xml = doc_xml.replace(
        "<w:sectPr>",
        f'<w:sectPr xmlns:r="{ns_r}">{hdr_ref}',
    )
    # Remove sample table entirely — Pandoc only reads styles, not sample content.
    # The table has an empty <w:tblGrid/> which triggers Word's "Table Properties 1"
    # auto-repair dialog every time the reference.docx is opened.
    doc_xml = re.sub(r'\s*<w:tbl>.*?</w:tbl>', '', doc_xml, flags=re.S)
    return doc_xml


# ---------------------------------------------------------------------------
# Patch document.xml.rels: add header + footer relationships
# ---------------------------------------------------------------------------
def patch_doc_rels(rels_xml: str) -> str:
    """Append header1 and footer1 relationships."""
    ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    additions = (
        f'  <Relationship Id="rId2" Type="{ns}/header" Target="header1.xml"/>\n'
        f'  <Relationship Id="rId3" Type="{ns}/footer" Target="footer1.xml"/>\n'
    )
    return rels_xml.replace("</Relationships>", additions + "</Relationships>")


# ---------------------------------------------------------------------------
# Patch [Content_Types].xml: add header + footer + png overrides
# ---------------------------------------------------------------------------
def patch_content_types(ct_xml: str) -> str:
    oxml = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    additions = (
        '  <Default Extension="png" ContentType="image/png"/>\n'
        '  <Override PartName="/word/header1.xml"'
        ' ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>\n'
        '  <Override PartName="/word/footer1.xml"'
        ' ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>\n'
    )
    return ct_xml.replace("</Types>", additions + "</Types>")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print(f"Scratch: {SCRATCH}")
    print(f"Output:  {OUT_DOCX}")

    # 1. Generate Pandoc default reference.docx
    ref_path = SCRATCH / "reference.docx"
    result = subprocess.run(
        ["pandoc", "-o", str(ref_path), "--print-default-data-file", "reference.docx"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"pandoc failed: {result.stderr}")
    print(f"Pandoc default extracted: {ref_path.stat().st_size} bytes")

    # 2. Unzip
    work = SCRATCH / "work"
    work.mkdir()
    with zipfile.ZipFile(ref_path, "r") as z:
        z.extractall(work)

    # 3. Replace theme
    theme_path = work / "word" / "theme" / "theme1.xml"
    theme_path.write_text(THEME_XML, encoding="utf-8")
    print("theme1.xml: replaced with OraDBA theme")

    # 4. Patch styles.xml
    styles_path = work / "word" / "styles.xml"
    styles_xml  = styles_path.read_text(encoding="utf-8")
    styles_xml  = patch_styles(styles_xml)
    styles_path.write_text(styles_xml, encoding="utf-8")
    print("styles.xml: heading colors, fonts, hyperlink patched")

    # 5. Patch document.xml (sectPr)
    doc_path = work / "word" / "document.xml"
    doc_xml  = doc_path.read_text(encoding="utf-8")
    doc_xml  = patch_document(doc_xml)
    doc_path.write_text(doc_xml, encoding="utf-8")
    print("document.xml: sectPr header/footer references added")

    # 6. Patch document.xml.rels
    rels_path = work / "word" / "_rels" / "document.xml.rels"
    rels_xml  = rels_path.read_text(encoding="utf-8")
    rels_xml  = patch_doc_rels(rels_xml)
    rels_path.write_text(rels_xml, encoding="utf-8")
    print("document.xml.rels: header/footer relationships added")

    # 7. Write header1.xml + rels
    header_path = work / "word" / "header1.xml"
    header_path.write_text(HEADER_XML, encoding="utf-8")

    header_rels_dir = work / "word" / "_rels"
    header_rels_dir.mkdir(exist_ok=True)
    (header_rels_dir / "header1.xml.rels").write_text(HEADER_RELS_XML, encoding="utf-8")
    print("header1.xml + rels: OraDBA logo header created")

    # 8. Write footer1.xml (no rels needed — no images)
    footer_path = work / "word" / "footer1.xml"
    footer_path.write_text(FOOTER_XML, encoding="utf-8")
    print("footer1.xml: oradba.ch | page number footer created")

    # 9. Copy OraDBA logo to word/media/image1.png
    media_dir = work / "word" / "media"
    media_dir.mkdir(exist_ok=True)
    if ORADBA_LOGO.exists():
        shutil.copy2(ORADBA_LOGO, media_dir / "image1.png")
        print(f"media/image1.png: OraDBA logo copied ({ORADBA_LOGO.stat().st_size} bytes)")
    else:
        print(f"WARNING: Logo not found at {ORADBA_LOGO} — header will show broken image")

    # 10. Patch [Content_Types].xml
    ct_path = work / "[Content_Types].xml"
    ct_xml  = ct_path.read_text(encoding="utf-8")
    ct_xml  = patch_content_types(ct_xml)
    ct_path.write_text(ct_xml, encoding="utf-8")
    print("[Content_Types].xml: header/footer/png types added")

    # 11. Repack
    if OUT_DOCX.exists():
        OUT_DOCX.unlink()
    with zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
        for path in sorted(work.rglob("*")):
            if path.is_file():
                zout.write(path, str(path.relative_to(work)))
    size_kb = OUT_DOCX.stat().st_size // 1024
    print(f"\nDone: {OUT_DOCX} ({size_kb} KB)")

    shutil.rmtree(SCRATCH)
    print("Scratch cleaned up")


if __name__ == "__main__":
    main()
