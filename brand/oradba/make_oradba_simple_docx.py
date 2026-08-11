"""Build oradba_simple.docx - plain OraDBA reference.docx without branding header/footer.

Same OraDBA color scheme, fonts, and styles as oradba.docx, but:
- No header (no logo)
- Footer: page number only (no oradba.ch)

Usage: python3 make_oradba_simple_docx.py
Output: /tmp/oradba_simple.docx
"""

import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
OUT_DOCX = Path("/tmp/oradba_simple.docx")
SCRATCH  = Path(tempfile.mkdtemp(prefix="oradba_simple_docx_"))

# ---------------------------------------------------------------------------
# OraDBA palette (uppercase hex, no #)
# ---------------------------------------------------------------------------
C_DARK    = "1E3446"
C_STEEL   = "3D6B8A"
C_ICE     = "A8C8D8"
C_WHITE   = "F0F5F8"
C_SURFACE = "1A2D3F"
C_SUCCESS = "00885A"
C_WARNING = "EF6C00"
C_MUTED   = "A0B9C8"

# ---------------------------------------------------------------------------
# Theme XML (identical to oradba.docx)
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
# Footer XML: page number only (no oradba.ch)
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
      <w:rPr><w:color w:val="{C_MUTED}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:fldChar w:fldCharType="begin"/>
    </w:r>
    <w:r>
      <w:rPr><w:color w:val="{C_MUTED}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:instrText xml:space="preserve"> PAGE </w:instrText>
    </w:r>
    <w:r>
      <w:rPr><w:color w:val="{C_MUTED}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
      <w:fldChar w:fldCharType="end"/>
    </w:r>
  </w:p>
</w:ftr>
""".format(C_MUTED=C_MUTED)


# ---------------------------------------------------------------------------
# Style patches (identical to make_oradba_docx.py)
# ---------------------------------------------------------------------------
def patch_styles(styles_xml: str) -> str:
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

    def patch_heading_color(xml: str, h_num: int, color: str) -> str:
        pattern = rf'(w:styleId="Heading{h_num}".{{0,800}}?<w:color[^/]*/?>)'
        def repl(m):
            block = m.group(1)
            block = re.sub(r'<w:color[^/]*/>', f'<w:color w:val="{color}"/>', block)
            return block
        return re.sub(pattern, repl, xml, flags=re.S)

    for i in [1, 2]:
        styles_xml = patch_heading_color(styles_xml, i, C_DARK)
    for i in [3, 4, 5, 6]:
        styles_xml = patch_heading_color(styles_xml, i, C_STEEL)
    for i in [7, 8, 9]:
        styles_xml = patch_heading_color(styles_xml, i, C_MUTED)

    styles_xml = re.sub(
        r'(w:styleId="Hyperlink".{0,400}?<w:color[^/]*/>)',
        lambda m: re.sub(r'<w:color[^/]*/>', f'<w:color w:val="{C_STEEL}"/>', m.group(1)),
        styles_xml, flags=re.S
    )

    styles_xml = re.sub(
        r'(w:styleId="VerbatimChar".{0,400}?)(</w:rPr>)',
        lambda m: m.group(1) + f'<w:color w:val="{C_DARK}"/>' + m.group(2),
        styles_xml, flags=re.S
    )

    OLD_COLORS = ["0E2841", "156082", "0F4761", "1F3864", "243F60", "0070C0"]
    for old in OLD_COLORS:
        styles_xml = styles_xml.replace(f'w:val="{old}"', f'w:val="{C_DARK}"')
        styles_xml = styles_xml.replace(f'w:val="{old.lower()}"', f'w:val="{C_DARK}"')

    styles_xml = re.sub(
        r'(w:styleId="Title".{0,800}?)<w:jc w:val="center"\s*/>',
        lambda m: m.group(1) + '<w:jc w:val="right"/>',
        styles_xml, flags=re.S
    )

    for sid in ("Subtitle", "Author", "Date"):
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

    styles_xml = re.sub(
        r'(w:styleId="Heading1".{0,600}?<w:pPr>)',
        lambda m: m.group(1) + '<w:pageBreakBefore/>',
        styles_xml, flags=re.S
    )

    return styles_xml


# ---------------------------------------------------------------------------
# Patch document.xml: footer reference only (no header)
# ---------------------------------------------------------------------------
def patch_document(doc_xml: str) -> str:
    ns_r = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    ftr_ref = '<w:footerReference w:type="default" r:id="rId2"/>'
    doc_xml = doc_xml.replace(
        "<w:sectPr>",
        f'<w:sectPr xmlns:r="{ns_r}">{ftr_ref}',
    )
    doc_xml = re.sub(r'\s*<w:tbl>.*?</w:tbl>', '', doc_xml, flags=re.S)
    return doc_xml


# ---------------------------------------------------------------------------
# Patch document.xml.rels: footer only
# ---------------------------------------------------------------------------
def patch_doc_rels(rels_xml: str) -> str:
    ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    addition = f'  <Relationship Id="rId2" Type="{ns}/footer" Target="footer1.xml"/>\n'
    return rels_xml.replace("</Relationships>", addition + "</Relationships>")


# ---------------------------------------------------------------------------
# Patch [Content_Types].xml: footer only
# ---------------------------------------------------------------------------
def patch_content_types(ct_xml: str) -> str:
    addition = (
        '  <Override PartName="/word/footer1.xml"'
        ' ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>\n'
    )
    return ct_xml.replace("</Types>", addition + "</Types>")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print(f"Scratch: {SCRATCH}")
    print(f"Output:  {OUT_DOCX}")

    ref_path = SCRATCH / "reference.docx"
    result = subprocess.run(
        ["pandoc", "-o", str(ref_path), "--print-default-data-file", "reference.docx"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"pandoc failed: {result.stderr}")
    print(f"Pandoc default extracted: {ref_path.stat().st_size} bytes")

    work = SCRATCH / "work"
    work.mkdir()
    with zipfile.ZipFile(ref_path, "r") as z:
        z.extractall(work)

    theme_path = work / "word" / "theme" / "theme1.xml"
    theme_path.write_text(THEME_XML, encoding="utf-8")
    print("theme1.xml: replaced with OraDBA theme")

    styles_path = work / "word" / "styles.xml"
    styles_xml  = styles_path.read_text(encoding="utf-8")
    styles_xml  = patch_styles(styles_xml)
    styles_path.write_text(styles_xml, encoding="utf-8")
    print("styles.xml: heading colors, fonts, hyperlink patched")

    doc_path = work / "word" / "document.xml"
    doc_xml  = doc_path.read_text(encoding="utf-8")
    doc_xml  = patch_document(doc_xml)
    doc_path.write_text(doc_xml, encoding="utf-8")
    print("document.xml: sectPr footer reference added (no header)")

    rels_path = work / "word" / "_rels" / "document.xml.rels"
    rels_xml  = rels_path.read_text(encoding="utf-8")
    rels_xml  = patch_doc_rels(rels_xml)
    rels_path.write_text(rels_xml, encoding="utf-8")
    print("document.xml.rels: footer relationship added")

    footer_path = work / "word" / "footer1.xml"
    footer_path.write_text(FOOTER_XML, encoding="utf-8")
    print("footer1.xml: page number only")

    ct_path = work / "[Content_Types].xml"
    ct_xml  = ct_path.read_text(encoding="utf-8")
    ct_xml  = patch_content_types(ct_xml)
    ct_path.write_text(ct_xml, encoding="utf-8")
    print("[Content_Types].xml: footer type added")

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
