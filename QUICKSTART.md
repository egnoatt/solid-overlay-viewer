# Quickstart

This repository includes a minimal Next.js viewer that renders synthetic in-code geometry. It does not yet include a backend service or file-based demo assets.

## Prerequisites

The planned implementation is expected to use:

- Node.js for the web viewer.
- Python for synthetic data generation and optional ICP backend experiments.
- Three.js or React Three Fiber for 3D rendering.
- FastAPI and Open3D for optional server-side ICP registration.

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
4. Inspect the deterministic synthetic dataset summary.

## Planned Backend Workflow

The optional ICP API is not implemented yet.

## Data Rule

Use synthetic assets only. Do not add real scans, restricted datasets, identifiable models, screenshots, videos, deployment artifacts, logs, generated support bundles, or domain-specific promotional content.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
