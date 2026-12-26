"""The Sock Casts a Long Shadow — a wordless standoff at rug level.

The camera sits low on the woven rug, almost in the fringe, so one
striped sock in the foreground stops being laundry and becomes the
tallest thing in the room. Afternoon light through the blinds throws
its shadow long and dark across the carpet, a gunfighter silhouette
stretched over the weave, far bigger than the sock that casts it.

Across that shadow waits the round robot vacuum, sensor eye narrowed
to a bright slit, one side brush hovering in the dust-moted light as
if it has not decided whether to advance or retreat. The rug fringe
in the near foreground reads like desert scrub at the edge of a
street where nobody has spoken yet, and nobody needs to: the whole
argument is posture, light, and who blinks first.

This entry deliberately carries no text in the image. The sock never
explains why it refuses to move, the vacuum never announces its
route, and the long shadow does all the talking for both of them.

The program itself stays deliberately plain and standard-library
only: it copies the bundled entry.png, located relative to this
file, into the output directory named by MAKEFUN_OUTPUT_DIR, with
/output as the fallback when that variable is not set.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    # The bundled picture lives beside this script, wherever the
    # repository is checked out, so anchor the source to __file__.
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit(f"bundled picture missing beside main.py: {source}")

    # The grader names its output folder through the environment;
    # fall back to /output for a plain local run without it.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
