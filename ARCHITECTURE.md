# Architecture

`solid-overlay-viewer` is a small, brand-neutral technical demonstrator with a client-side web viewer, planned optional local registration service, planned synthetic data tools, and planned reproducible tests.

## Components

### Web Viewer

The viewer provides the primary interactive experience:

- Synthetic mesh rendering generated in code.
- Synthetic point-cloud rendering generated in code.
- Shared 3D scene with orbit controls.
- Visibility toggles for mesh and point cloud.
- Dataset summary for the generated placeholder.
- No hosted backend, cloud API, or managed service dependency.

Future viewer work may add:

- Mesh loading for STL and, optionally, glTF/GLB.
- Point-cloud loading for PLY.
- Basic prealignment helpers such as centering and simple axis alignment.
- Optional registration request to a local or self-hosted API.
- Display of transform and quality metrics.

### ICP API

The optional ICP API is not implemented yet. It is not part of the public MVP and is not required to run the viewer. If added later, it should be local or self-hosted, with no required hosted backend or cloud API dependency. It is expected to expose registration endpoints for synthetic experiments:

- Health endpoint.
- ICP registration endpoint.
- Structured request and response schemas.
- Configurable registration parameters.
- Safe local defaults with generic CORS configuration.

### Tools

The tools folder is currently a placeholder. It is expected to contain scripts for:

- Generating synthetic mesh assets.
- Sampling synthetic point clouds from mesh surfaces.
- Applying known transformations.
- Adding controlled noise, outliers, and partial coverage.
- Running repeatable accuracy experiments.

### Tests

Tests are planned. They should use small synthetic fixtures only and verify:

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
  -> optional local/self-hosted ICP API
  -> estimated transform
  -> accuracy metrics
```

## Public Boundary

The project must remain generic. All examples, data, metrics, and documentation must use synthetic data and neutral terminology.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
