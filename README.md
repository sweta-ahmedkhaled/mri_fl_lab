# MRI-FL-Lab

Experimental codebase for the master's thesis: federated, temporal self-supervised learning (JEPA-style) on longitudinal brain MRI, built on a brain-MRI foundation backbone.

## Structure

```
mri_fl_lab/
├── src/                 # importable package: models, data, training, federation
│   └── data/            # dataset loaders, transforms, server-path resolution
├── configs/             # YAML configs — one file = one reproducible run
│   └── local.example.yaml
├── scripts/             # entry-point scripts (smoke tests, training launchers)
├── experiments/         # run outputs: logs, configs-used, metrics (gitignored beyond .gitkeep)
├── notebooks/           # exploration notebooks (kept light, not the source of truth)
├── docs/                # live experiment notes that feed the thesis/papers
└── lab_roadmap.md       # staged plan for the experimental-lab tooling
```

## Stage 0 status

- [x] Repo skeleton
- [x] `.gitignore` for data/checkpoints/large artifacts
- [x] Local-config pattern for machine-specific dataset paths
- [x] Minimal data-loading smoke test
- [ ] First successful run on the server

## Quick start (server side)

```bash
git clone <repo-url> mri_fl_lab
cd mri_fl_lab
cp configs/local.example.yaml configs/local.yaml   # then edit data_root to the server path
pip install -r requirements.txt
python scripts/smoke_test_data.py
```

`configs/local.yaml` is gitignored — each machine (Mac, server) keeps its own copy with the
correct `data_root`, so the same code and configs run unmodified on both.
