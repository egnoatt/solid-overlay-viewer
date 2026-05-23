# Viewer App

This app is the first minimal technical baseline for `solid-overlay-viewer`.

It loads a generated synthetic mesh, generated synthetic point cloud, and generated transform metadata in a shared 3D scene. No backend calls, real assets, screenshots, videos, or external datasets are used.

The repository includes generated synthetic demo files under `public/demo/`. The viewer keeps an in-code fallback if those files cannot be loaded.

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
- File-backed synthetic STL, PLY, and JSON metadata loading.
- In-code fallback geometry for resilience.
- No ICP backend integration yet.

## Disclaimer

This app is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
