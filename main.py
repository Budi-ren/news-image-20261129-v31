"""News Image entry for make.fun (news-image-20261129).

Writes the bundled front-page image to /output/entry.png.

The image is stored in this repository as base64 text (entry.png.b64) so
the repository stays text-only; this program decodes it and writes the
exact PNG bytes to /output/entry.png.

Deterministic and network-free: the same input always produces the same
output bytes, and the program makes no network requests.
"""

import base64
import os
import sys

_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_MAX_BYTES = 1_048_576  # competition cap: entry image at most 1 MiB


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png.b64")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "r", encoding="ascii") as f:
        b64 = f.read()
    data = base64.b64decode(b64)
    if not data.startswith(_PNG_SIGNATURE):
        raise SystemExit("entry.png.b64 does not decode to a PNG image")
    if len(data) > _MAX_BYTES:
        raise SystemExit("decoded entry.png exceeds the 1 MiB cap")
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
