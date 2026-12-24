#!/usr/bin/env python3
"""Copy three files of the built site to the earlier names that memo PDFs link."""
import argparse
from pathlib import Path
import shutil

EARLIER_NAMES = {
    # Memo 30 links this name.
    "memos/LightWorkMemo028-r7-NoiseTemp.pdf": "memos/memo-028-r7.pdf",
    # Memos 34 and 35 link this name.
    "memos/LightWorkMemo032-PailOfMilkyWay-r5.pdf": "memos/memo-032-r5.pdf",
    # Memo 34 links this name.
    "notes/ElAxisCm.pdf": "templates/elevation-axis/elevation-axis.pdf",
}


def publish(site):
    for earlier, current in EARLIER_NAMES.items():
        target = site / earlier
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(site / current, target)
    print(f"Copied {len(EARLIER_NAMES)} files to their earlier names")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    args = parser.parse_args()
    publish(args.site)
