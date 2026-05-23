# Viewer App

This app is the first minimal technical baseline for `solid-overlay-viewer`.

It renders a synthetic mesh placeholder and a synthetic point-cloud placeholder in a shared 3D scene. The point cloud is generated in code from simple geometry with a deterministic transform and small synthetic noise. No backend calls, real assets, screenshots, videos, or external datasets are used.

The repository also includes generated synthetic demo files under `public/demo/`. The current viewer does not load those files yet; it still uses in-code geometry for the first minimal baseline.

## Commands

From the repository root:

```bash
npm install
npm run dev
npm run build
npm run lint
npm run typecheck
```

Generate demo files from the repository root:

```bash
python3 tools/generate_synthetic_data.py
```

## Current Scope

- Mesh visibility toggle.
- Point-cloud visibility toggle.
- Camera orbit controls.
- Synthetic in-code data only.
- Generated demo files available for later file-loading work.
- No ICP backend integration yet.

## Disclaimer

This app is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
