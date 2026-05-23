# Quickstart

This repository includes a minimal Next.js viewer that loads generated synthetic demo files from `apps/viewer/public/demo/`. It also keeps an in-code fallback if those files cannot be loaded. The public MVP is client-side first and does not require a hosted backend or cloud API.

## Prerequisites

The planned implementation is expected to use:

- Node.js for the web viewer.
- Python for synthetic data generation and optional ICP backend experiments.
- Three.js or React Three Fiber for 3D rendering.
- FastAPI and Open3D only if a local or self-hosted ICP service is added later.

Install dependencies from the repository root:

```bash
npm install
```

Start the viewer:

```bash
npm run dev
```

Build the viewer:

```bash
npm run build
```

Run checks:

```bash
npm run lint
npm run typecheck
```

## Generate Synthetic Demo Files

The repository includes a deterministic generator for public-safe demo files:

```bash
python3 tools/generate_synthetic_data.py
```

The generated files are written to `apps/viewer/public/demo/`:

- `synthetic_reference.stl`
- `synthetic_point_cloud.ply`
- `synthetic_transform.json`

The current viewer loads these files and displays basic transform metadata. It uses in-code fallback geometry only if file loading fails.

## Current Local Checks

From the repository root, useful read-only checks are:

```bash
git status --short
find . -maxdepth 3 -type f | sort
```

## Planned Viewer Workflow

1. Open the local viewer.
2. Toggle mesh and point-cloud visibility.
3. Orbit the camera around the synthetic scene.
4. Inspect the deterministic synthetic dataset metadata.

## Planned Backend Workflow

The optional ICP API is not implemented yet. No hosted backend is required for the current project. If added later, the ICP API will be local or self-hosted and optional.

## Data Rule

Use synthetic assets only. Do not add real scans, restricted datasets, identifiable models, screenshots, videos, deployment artifacts, logs, generated support bundles, or domain-specific promotional content.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
