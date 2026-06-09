#!/usr/bin/env python
"""Stage 0 smoke test: confirm the dataset is reachable and readable on THIS machine.

Run this right after pulling the repo on the server (and again on the Mac if you
keep a small local subset). It deliberately does as little as possible:

  1. resolve data_root from this machine's local.yaml
  2. discover scan files
  3. load a handful and print shape / dtype / value-range stats

If this passes, the plumbing (paths, env, I/O libs, dataset format) is sound and
you can move to Stage 1 (config-driven runs) with confidence.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.utils.paths import load_local_config, scaffold_local_config_if_missing
from src.data.loader import discover_scans, MRIScanDataset

N_SAMPLES_TO_LOAD = 3


def main():
    if scaffold_local_config_if_missing():
        print(
            "Created configs/local.yaml from the example template.\n"
            "Edit it now to set `data_root` for THIS machine, then re-run this script."
        )
        return

    cfg = load_local_config()
    data_root = cfg["data_root"]
    print(f"data_root resolved to: {data_root}")

    records = discover_scans(data_root)
    print(f"Discovered {len(records)} scan file(s).")
    if not records:
        print(
            "No files matched the default pattern '**/*.nii*'.\n"
            "Open src/data/loader.py and adjust `pattern` / discovery logic to match "
            "the actual dataset layout on the server."
        )
        return

    print(f"\nFirst {min(N_SAMPLES_TO_LOAD, len(records))} record(s) found:")
    for r in records[:N_SAMPLES_TO_LOAD]:
        print(f"  subject={r.subject_id:<15} path={r.path}")

    print(f"\nLoading {min(N_SAMPLES_TO_LOAD, len(records))} volume(s) — this may take a moment...")
    dataset = MRIScanDataset(records[:N_SAMPLES_TO_LOAD])
    for i in range(len(dataset)):
        item = dataset[i]
        vol = item["volume"]
        print(
            f"  [{i}] subject={item['subject_id']:<15} "
            f"shape={item['shape']} dtype={vol.dtype} "
            f"min={vol.min():.3f} max={vol.max():.3f} mean={vol.mean():.3f}"
        )

    print("\nSmoke test passed — loading pipeline works on this machine.")


if __name__ == "__main__":
    main()
