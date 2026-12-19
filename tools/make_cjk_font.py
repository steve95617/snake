"""Cut Noto Sans HK down to the Chinese characters the game uses.

Usage: python3 tools/make_cjk_font.py <path to NotoSansHK[wght].ttf>
Source: google/fonts ofl/notosanshk (SIL OFL 1.1). Writes static 500 and 700
instances as woff (zlib; no Brotli needed) into public/fonts/, renamed "Snake HK" because the licence
reserves the name "Source" for unmodified versions. Re-run after adding new
Chinese text to public/index.html or public/manifest.webmanifest.
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "fonts"


def wanted_text():
    text = ""
    for f in ["public/index.html", "public/manifest.webmanifest"]:
        text += (ROOT / f).read_text(encoding="utf-8")
    chars = {c for c in text if ord(c) >= 0x2000}
    return "".join(sorted(chars))


def rename(font, family):
    for rec in font["name"].names:
        if rec.nameID in (1, 4, 16, 21):
            rec.string = family if rec.nameID in (1, 16, 21) else f"{family} {font.weight_label}"
        elif rec.nameID == 6:
            rec.string = family.replace(" ", "") + "-" + font.weight_label


def main(src):
    chars = wanted_text()
    print(f"{len(chars)} characters:", chars)
    for weight, label in [(500, "Medium"), (700, "Bold")]:
        font = TTFont(src)
        font = instancer.instantiateVariableFont(font, {"wght": weight})
        opts = subset.Options()
        opts.flavor = "woff"
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        opts.notdef_outline = True
        sub = subset.Subsetter(opts)
        sub.populate(text=chars)
        sub.subset(font)
        font.weight_label = label
        rename(font, "Snake HK")
        out = OUT / f"snake-hk-{weight}.woff"
        font.flavor = "woff"
        font.save(out)
        print("wrote", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main(sys.argv[1])
