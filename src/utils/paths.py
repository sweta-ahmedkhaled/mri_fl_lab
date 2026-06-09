"""Resolve machine-specific paths via configs/local.yaml.

Pattern: shared code and configs never hardcode a filesystem path. Instead they
ask `load_local_config()` for `data_root` / `output_root`, and each machine
(Mac, server, ...) keeps its own gitignored `configs/local.yaml` pointing at
the right place. This lets the exact same commit run unmodified everywhere.

Usage:
    from src.utils.paths import load_local_config
    cfg = load_local_config()
    data_root = cfg["data_root"]
"""

from pathlib import Path
import shutil
import yaml

CONFIG_DIR = Path(__file__).resolve().parents[2] / "configs"
LOCAL_CONFIG = CONFIG_DIR / "local.yaml"
EXAMPLE_CONFIG = CONFIG_DIR / "local.example.yaml"


def load_local_config() -> dict:
    """Load this machine's local config, guiding the user to create one if missing."""
    if not LOCAL_CONFIG.exists():
        raise FileNotFoundError(
            f"\nNo local config found at {LOCAL_CONFIG}.\n"
            f"This is expected on a fresh checkout — each machine needs its own copy.\n\n"
            f"Run:\n  cp {EXAMPLE_CONFIG} {LOCAL_CONFIG}\n"
            f"then edit `data_root` (and `output_root` if needed) for THIS machine.\n"
            f"`local.yaml` is gitignored, so this never gets committed or overwritten by git.\n"
        )

    with open(LOCAL_CONFIG) as f:
        cfg = yaml.safe_load(f)

    required = ["data_root", "output_root"]
    missing = [k for k in required if k not in cfg]
    if missing:
        raise KeyError(f"{LOCAL_CONFIG} is missing required keys: {missing}")

    data_root = Path(cfg["data_root"]).expanduser()
    if not data_root.exists():
        raise FileNotFoundError(
            f"`data_root` in {LOCAL_CONFIG} does not exist: {data_root}\n"
            f"Update it to point at the dataset location on this machine."
        )

    cfg["data_root"] = str(data_root)
    return cfg


def scaffold_local_config_if_missing() -> bool:
    """Copy the example config to local.yaml if it doesn't exist yet. Returns True if created."""
    if LOCAL_CONFIG.exists():
        return False
    shutil.copy(EXAMPLE_CONFIG, LOCAL_CONFIG)
    return True
