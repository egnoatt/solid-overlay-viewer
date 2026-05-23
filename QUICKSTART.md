# Quickstart

This repository is currently a clean scaffold for a future 3D mesh and point-cloud overlay viewer. It does not yet include a runnable application, backend service, or generated demo assets.

## Prerequisites

The planned implementation is expected to use:

- Node.js for the web viewer.
- Python for synthetic data generation and optional ICP backend experiments.
- Three.js or React Three Fiber for 3D rendering.
- FastAPI and Open3D for optional server-side ICP registration.

Exact installation commands will be added once the viewer and backend are implemented.

## Current Local Checks

From the repository root, useful read-only checks are:

```bash
git status --short
find . -maxdepth 3 -type f | sort
```

## Planned Viewer Workflow

1. Generate or load synthetic mesh and point-cloud assets.
2. Start the web viewer.
3. Toggle mesh and point-cloud visibility.
4. Apply prealignment helpers.
5. Optionally call the ICP backend.
6. Inspect recovered transform metrics.

## Planned Backend Workflow

1. Start the optional ICP API.
2. Send sampled source and target point sets to the registration endpoint.
3. Receive the estimated transformation matrix and quality metrics.

## Data Rule

Use synthetic assets only. Do not add real scans, restricted datasets, identifiable models, screenshots, videos, deployment artifacts, logs, generated support bundles, or domain-specific promotional content.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
