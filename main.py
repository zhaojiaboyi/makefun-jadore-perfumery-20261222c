import os, tempfile
TEXT = """Kitchen Perfumery — inspired by J'adore

A golden floral, rebuilt from pantry and garden, no laboratory required.

Formula (one small 30 ml spray bottle, made in a clean jam jar):
- 20 ml food-grade vodka (the carrier; it evaporates and leaves the flowers)
- 6 drops jasmine absolute or 1 tsp dried jasmine buds steeped 48 hours
- 4 drops ylang-ylang essential oil
- 3 drops Damask rose absolute, or petals of one fragrant garden rose
- 2 drops pear essence, or the peel of one ripe Williams pear
- 1 drop vanilla extract (the warm base that makes it linger)
- A pinch of ground cardamom, strained out before bottling

Method:
1. Warm the vodka gently in a bain-marie; never boil it.
2. Add flowers and pear peel, seal, rest 48 hours in the dark, shaking daily.
3. Strain through coffee filter paper, add the essential oils and vanilla.
4. Rest one more week. The scent rounds out; sharp alcohol notes fade.
5. Decant into a spray bottle. Label it with the date, like a real perfumer.

Wear: one spray on each wrist, one at the throat. Expect jasmine first,
rose in the heart, vanilla and pear in the dry-down — bright, feminine,
unmistakably golden. Patch-test first; kitchen perfume is for joy, not
for selling, and never spray near eyes or broken skin.
"""
def main():
    for section in ("Formula", "Method:", "Wear:"):
        assert section in TEXT, f"missing section: {section}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = TEXT.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        dest = os.path.join(out_dir, "entry.txt")
        os.replace(tmp, dest)
        os.chmod(dest, 0o644)
        with open(dest, "rb") as f:
            assert f.read() == data, "read-back mismatch"
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
if __name__ == "__main__":
    main()
