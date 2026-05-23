# Data Policy

This repository must contain public-safe data only.

## Allowed

- Synthetic mesh assets generated specifically for this project.
- Synthetic point clouds generated from those meshes.
- Small synthetic fixtures for tests.
- Metadata describing synthetic generation parameters.
- Public documentation that describes generic software behavior.

## Not Allowed

- Real scans or captured point clouds.
- Real-world or organization-specific models.
- Screenshots or videos from non-public systems, labs, demos, dashboards, source repositories, or deployments.
- Diagnostic packs, logs, runtime dumps, environment files, ZIP archives, generated support bundles, or local machine listings.
- Credentials, tokens, API keys, analytics IDs, non-public URLs, personal contact details, or deployment-specific configuration.
- Promotional copy, performance claims, third-party claims, or references to non-public work.

## Synthetic Data Requirements

Synthetic assets should be:

- Generated from code that is included in this repository.
- Small enough for normal Git storage.
- Documented with random seeds and transform metadata.
- Free of real-world branding or identifiers.
- Suitable for public review and reuse.

The approved demo location for reviewed generated assets is `apps/viewer/public/demo/`.

## Review Before Commit

Before committing generated assets, run a public-boundary scan and manually inspect:

- Filenames.
- Asset metadata.
- README and documentation references.
- Source comments.
- Test fixtures.

## Disclaimer

This project is a technical demonstrator. It uses synthetic data only. It is not validated for production, safety-critical, industrial, regulated, or metrology use.
