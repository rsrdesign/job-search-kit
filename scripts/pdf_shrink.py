#!/usr/bin/env python3
"""Make an exported CV or cover letter PDF smaller, without changing how it looks.

Figma (and some other design tools) write page drawing commands with long
decimal numbers such as 123.456789. Rounding them to two decimals and
recompressing usually makes the file about a third smaller, which helps with
job portals that cap uploads at 2 MB. Text stays real text: selectable,
searchable and readable by an ATS.

Usage:
  python3 pdf_shrink.py IN.pdf OUT.pdf [--decimals 2]

Needs pikepdf (pip install pikepdf). Run it after pdf_metadata.py: it keeps
the document properties. Always open the result and check it before sending.
"""
import argparse
import os
import re
import sys

try:
    import pikepdf
except ImportError:
    sys.exit("pdf_shrink.py needs pikepdf: pip install pikepdf")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--decimals", type=int, default=2, help="decimals to keep (default 2)")
    a = ap.parse_args()

    d = max(1, a.decimals)
    num = re.compile(rb"-?\d+\.\d{%d,}" % (d + 1))

    def rnd(m):
        s = ("%.*f" % (d, float(m.group(0)))).rstrip("0").rstrip(".")
        return (s if s not in ("-0", "") else "0").encode()

    def fix(stream):
        stream.write(num.sub(rnd, stream.read_bytes()))

    pdf = pikepdf.open(a.src)
    for page in pdf.pages:
        contents = page.obj.get("/Contents")
        if contents is not None:
            for s in contents if isinstance(contents, pikepdf.Array) else [contents]:
                fix(s)
        fonts = page.obj.get("/Resources", {}).get("/Font", {})
        for key in list(fonts.keys()):
            font = fonts[key]
            if "/CharProcs" in font:  # Type 3 fonts draw glyphs with the same commands
                for name in list(font.CharProcs.keys()):
                    fix(font.CharProcs[name])
    pdf.save(a.dst, compress_streams=True, recompress_flate=True,
             object_stream_mode=pikepdf.ObjectStreamMode.generate)

    before, after = os.path.getsize(a.src), os.path.getsize(a.dst)
    print(f"{a.src}: {before/1e6:.2f} MB -> {a.dst}: {after/1e6:.2f} MB ({100*(before-after)/before:.0f}% smaller)")


if __name__ == "__main__":
    main()
