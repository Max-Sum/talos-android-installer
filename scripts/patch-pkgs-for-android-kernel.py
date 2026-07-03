#!/usr/bin/env python3
from pathlib import Path

KERNEL_TARBALL_SHA256 = "32812249563bfab3b722a4eeea8bd36f4f61329df5948eb56e09d7b5eb205fdb"
KERNEL_TARBALL_SHA512 = "110ea7a91a5d39701f94312b46cb2871fc8b4df3f5b406d7f6eab9c45f17ca0c10024a5321d37cf318cc4368328d28e9355becde6822d349c59b286fbca8e06e"


def replace_once(text: str, old: str, new: str, path: Path) -> str:
    if old not in text:
        raise SystemExit(f"{path}: expected text not found: {old!r}")

    return text.replace(old, new, 1)


def set_config(path: Path, key: str, value: str) -> None:
    lines = path.read_text().splitlines()
    enabled = f"{key}={value}"
    disabled = f"# {key} is not set"

    for i, line in enumerate(lines):
        if line == enabled:
            return

        if line.startswith(f"{key}=") or line == disabled:
            lines[i] = enabled
            path.write_text("\n".join(lines) + "\n")
            return

    lines.append(enabled)
    path.write_text("\n".join(lines) + "\n")


def patch_kernel_source() -> None:
    path = Path("kernel/prepare/pkg.yaml")
    text = path.read_text()

    text = replace_once(
        text,
        'url: https://cdn.kernel.org/pub/linux/kernel/v{{ regexReplaceAll "(\\\\d+)(.\\\\d+)(\\\\.\\\\d+)?$" .linux_version "${1}" }}.x/linux-{{ .linux_version }}.tar.xz',
        "url: https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/snapshot/linux-{{ .linux_version }}.tar.gz",
        path,
    )
    text = replace_once(text, "destination: linux.tar.xz", "destination: linux.tar.gz", path)
    text = replace_once(text, 'sha256: "{{ .linux_sha256 }}"', f'sha256: "{KERNEL_TARBALL_SHA256}"', path)
    text = replace_once(text, 'sha512: "{{ .linux_sha512 }}"', f'sha512: "{KERNEL_TARBALL_SHA512}"', path)
    text = replace_once(text, "tar -xJf linux.tar.xz --strip-components=1 -C /src", "tar -xzf linux.tar.gz --strip-components=1 -C /src", path)

    path.write_text(text)


def patch_arm64_config() -> None:
    path = Path("kernel/build/config-arm64")

    set_config(path, "CONFIG_ANDROID_BINDER_IPC", "y")
    set_config(path, "CONFIG_ANDROID_BINDERFS", "y")
    set_config(path, "CONFIG_ANDROID_BINDER_DEVICES", '"binder,hwbinder,vndbinder"')
    set_config(path, "CONFIG_DMABUF_HEAPS", "y")
    set_config(path, "CONFIG_DMABUF_HEAPS_SYSTEM", "y")
    set_config(path, "CONFIG_DMABUF_HEAPS_CMA", "y")


def main() -> None:
    patch_kernel_source()
    patch_arm64_config()


if __name__ == "__main__":
    main()
