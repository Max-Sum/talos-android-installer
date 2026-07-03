# Talos Android Installer

This repository hosts a manual GitHub Actions workflow for building a Talos ARM64 kernel image with Android Binder and DMA-BUF heap support.

Run **Actions -> Build Talos Android kernel -> Run workflow**.

Default output image:

```text
ghcr.io/max-sum/talos-android-installer/kernel:v1.12.0-58-g86d6af1-android-arm64
```

The workflow builds from `siderolabs/pkgs` commit `86d6af1aaf2b8180e549109986ca9689527da7e7`, patches the ARM64 kernel config, and pushes a `linux/arm64` kernel image to GHCR.

To push to an existing package such as `ghcr.io/max-sum/kernel`, run the workflow with `image_namespace=max-sum`. If the repository token is not allowed to write that package, add a `GHCR_TOKEN` repository secret with `write:packages`.
