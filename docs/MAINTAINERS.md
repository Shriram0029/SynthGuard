# SynthGuard Documentation Maintenance

## Regenerating Documentation SVGs
```bash
python scripts/generate_readme_assets.py
```

## Security & Hygiene Notes (Audit Findings)
- `layer2and3/backend/.env` and `orchestrator/.env` are currently tracked in Git; rotate any sensitive keys and remove `.env` files from tracking in a separate cleanup PR.
- `venv/` and `node_modules/` directories are currently committed in the repository.
