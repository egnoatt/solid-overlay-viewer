# Architecture

`solid-overlay-viewer` is planned as a small, brand-neutral technical demonstrator with a web viewer, optional registration backend, synthetic data tools, and reproducible tests.

## Components

### Web Viewer

The viewer will provide the primary interactive experience:

- Mesh loading for STL and, optionally, glTF/GLB.
- Point-cloud loading for PLY.
- Shared 3D scene with orbit controls.
- Visibility toggles for mesh and point cloud.
- Basic prealignment helpers such as centering and simple axis alignment.
- Optional registration request to a backend API.
- Display of transform and quality metrics.

### ICP API

The optional backend will expose registration endpoints for synthetic experiments:

- Health endpoint.
- ICP registration endpoint.
- Structured request and response schemas.
- Configurable registration parameters.
- Safe local defaults with generic CORS configuration.

### Tools

The tools folder will contain scripts for:

- Generating synthetic mesh assets.
- Sampling synthetic point clouds from mesh surfaces.
- Applying known transformations.
- Adding controlled noise, outliers, and partial coverage.
- Running repeatable accuracy experiments.

### Tests

Tests should use small synthetic fixtures only. They should verify:

- Synthetic asset generation.
- Transform math.
- Registration response shape.
- Accuracy metric calculations.
- Viewer data-loading assumptions where practical.

## Planned Data Flow

```text
Synthetic mesh
  -> sampled point cloud
  -> known transform
  -> optional noise and outliers
  -> viewer overlay
  -> optional ICP API
  -> estimated transform
  -> accuracy metrics
```

## Public Boundary

The project must remain generic. All examples, data, metrics, and documentation must use synthetic data and neutral terminology.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
