# Accuracy Experiments

This document defines the planned synthetic-only accuracy experiment design for `solid-overlay-viewer`.

## Goal

Measure whether the demo registration workflow can recover a known transformation between a synthetic mesh and a generated point cloud.

These experiments are for software validation of the demonstrator only. They are not metrology validation, calibration evidence, certification, or real-world performance claims.

The public MVP does not require a hosted backend or cloud API. Initial experiments should be reproducible from generated files and local scripts. If ICP automation is added later, it should run through optional local or self-hosted tooling.

## Synthetic Asset Design

Use an asymmetric synthetic mesh so that rotations are observable and ambiguous symmetries are reduced.

Recommended first asset:

- A stepped bracket or asymmetric block.
- Dimensions expressed in arbitrary units.
- No real object, organization-specific object, scan, screenshot, or captured model.

The current generator in `tools/generate_synthetic_data.py` creates this first synthetic dataset as:

- `apps/viewer/public/demo/synthetic_reference.stl`
- `apps/viewer/public/demo/synthetic_point_cloud.ply`
- `apps/viewer/public/demo/synthetic_transform.json`

## Generated Point Cloud

The point cloud should be generated from the synthetic mesh by:

1. Sampling points from mesh surfaces.
2. Applying a known rigid transform.
3. Optionally adding noise.
4. Optionally adding outliers.
5. Optionally removing a region to simulate partial coverage.

Each generated dataset should include metadata:

```json
{
  "seed": 1234,
  "source_mesh": "asymmetric-bracket.stl",
  "point_cloud": "asymmetric-bracket-cloud.ply",
  "translation": [12.0, -4.0, 8.0],
  "rotation_degrees": [5.0, -3.0, 12.0],
  "noise_sigma": 0.0,
  "outlier_ratio": 0.0,
  "partial_coverage": false
}
```

The current metadata is written to `synthetic_transform.json` and includes the fixed seed, point count, translation, rotation, noise setting, source filenames, and synthetic box definitions.

## Metrics

Report at least:

- RMSE after registration.
- Translation error.
- Rotation error in degrees.
- Fitness or inlier ratio.
- Runtime.
- Number of source and target points.
- Random seed.

## Scenarios

Recommended initial scenarios:

| Scenario | Noise | Outliers | Coverage |
|---|---:|---:|---|
| clean | none | 0% | full |
| low-noise | low | 0% | full |
| medium-noise | medium | 0% | full |
| high-noise | high | 0% | full |
| low-outliers | low | 5% | full |
| medium-outliers | medium | 10% | full |
| partial-coverage | low | 0% | partial |
| sparse | low | 0% | full, low point count |

## Acceptance Targets

Initial targets should be descriptive, not promotional. For example:

- The pipeline runs without errors.
- The estimated transform is finite.
- Metrics are recorded consistently.
- Results are reproducible for a fixed random seed.

Do not publish production, industrial, safety, regulated, or metrology claims.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
