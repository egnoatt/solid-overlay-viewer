# solid-overlay-viewer

`solid-overlay-viewer` is a brand-neutral open-source technical demonstrator for overlaying a solid 3D mesh with point-cloud data and experimenting with alignment workflows.

![Synthetic mesh and point-cloud overlay demo](./apps/viewer/public/screenshots/viewer-demo.png)

The project is intended to show reusable patterns for:

- Loading and displaying mesh assets such as STL or glTF/GLB.
- Loading and displaying point-cloud assets such as PLY.
- Toggling mesh and point-cloud visibility in a shared 3D scene.
- Applying simple prealignment helpers.
- Optionally calling a local or self-hosted FastAPI/Open3D service for ICP registration experiments in a later phase.
- Running reproducible accuracy experiments with synthetic data only.

## Current Status

This repository contains an initial minimal viewer app. It loads a generated synthetic STL mesh, a generated synthetic PLY point cloud, and JSON transform metadata from `apps/viewer/public/demo/`. It keeps an in-code fallback for resilience. It does not contain a backend implementation, real-world scan data, screenshots, videos, or identifiable files.

The repository also includes the deterministic generator that creates those demo files from simple in-code geometry.

The public MVP is an early technical demonstrator. It is client-side first, uses synthetic data only, and does not require a hosted backend, cloud API, or managed service. If an ICP service is added later, it will be documented as optional local or self-hosted infrastructure.

## Public-Safe Data Policy

Only synthetic demo assets should be added to this repository. Real scans, restricted datasets, identifiable assets, credentials, logs, screenshots, videos, deployment artifacts, or generated support bundles should not be committed.

## Planned Structure

```text
apps/viewer/          Client-side web viewer application
services/icp-api/     Placeholder for optional local/self-hosted ICP service
tools/                Synthetic data and experiment utilities
tests/fixtures/       Small synthetic test fixtures
```

## Synthetic Demo Data

Generate the demo mesh, point cloud, and transform metadata with:

```bash
python3 tools/generate_synthetic_data.py
```

The generator writes:

- `apps/viewer/public/demo/synthetic_reference.stl`
- `apps/viewer/public/demo/synthetic_point_cloud.ply`
- `apps/viewer/public/demo/synthetic_transform.json`

These files are generated from code using a fixed random seed. They are not real scans or external assets.

## Documentation

- [QUICKSTART.md](./QUICKSTART.md)
- [ARCHITECTURE.md](./ARCHITECTURE.md)
- [ACCURACY_EXPERIMENTS.md](./ACCURACY_EXPERIMENTS.md)
- [DATA_POLICY.md](./DATA_POLICY.md)

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use. Accuracy experiments should not be interpreted as certification, calibration, or performance claims for real-world measurement systems.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](./LICENSE).
