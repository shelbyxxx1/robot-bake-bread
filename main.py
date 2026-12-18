"""Emit the prepared robot-baker image as the competition entry.

The artwork ships beside this file as ``asset.png``.  At grade time the
program copies those exact bytes to ``entry.png`` inside the output
directory chosen by the harness, falling back to ``/output`` when the
harness does not name one.  Copying byte for byte keeps the judged
picture identical to the artwork that was reviewed before submission.
"""

import os
import shutil
from pathlib import Path


def entry_destination() -> Path:
    """Return where the graded image must land."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured) if configured else Path("/output")
    return output_dir / "entry.png"


def main() -> None:
    source = Path(__file__).resolve().parent / "asset.png"
    destination = entry_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
