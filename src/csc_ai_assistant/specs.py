"""Photo and signature specification checks.

Presets reflect sizes commonly used at CSC counters. Portal limits change,
so always confirm the limit shown on the portal at upload time.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ImagePreset:
    key: str
    label: str
    width_px: int | None
    height_px: int | None
    max_size_kb: float
    formats: tuple[str, ...] = ("jpg", "jpeg")


PRESETS: dict[str, ImagePreset] = {
    "nsdl_photo": ImagePreset("nsdl_photo", "NSDL PAN photo", 197, 276, 50),
    "nsdl_signature": ImagePreset("nsdl_signature", "NSDL PAN signature", 354, 157, 50),
    "protean_dsc_photo": ImagePreset("protean_dsc_photo", "Protean DSC photo", None, None, 20),
    "protean_dsc_signature": ImagePreset(
        "protean_dsc_signature", "Protean DSC signature", None, None, 10
    ),
    "passport_photo": ImagePreset("passport_photo", "Passport photo 2x2 inch at 300 DPI", 600, 600, 240),
}


@dataclass(frozen=True)
class SpecResult:
    preset: ImagePreset
    width_px: int
    height_px: int
    size_kb: float
    problems: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return not self.problems

    def summary(self) -> str:
        status = "OK" if self.ok else "NOT OK"
        lines = [
            f"{self.preset.label}: {status}",
            f"Image: {self.width_px}x{self.height_px} px, {self.size_kb:.1f} KB",
        ]
        lines.extend(f"- {problem}" for problem in self.problems)
        return "\n".join(lines)


def get_preset(key: str) -> ImagePreset:
    normalized = key.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in PRESETS:
        known = ", ".join(sorted(PRESETS))
        raise KeyError(f"Unknown preset {key!r}. Known presets: {known}")
    return PRESETS[normalized]


def check_dimensions(
    preset_key: str, width_px: int, height_px: int, size_kb: float
) -> SpecResult:
    preset = get_preset(preset_key)
    problems: list[str] = []
    if preset.width_px is not None and width_px != preset.width_px:
        problems.append(f"Width should be {preset.width_px} px, found {width_px} px.")
    if preset.height_px is not None and height_px != preset.height_px:
        problems.append(f"Height should be {preset.height_px} px, found {height_px} px.")
    if size_kb > preset.max_size_kb:
        problems.append(
            f"File size should be at most {preset.max_size_kb:g} KB, found {size_kb:.1f} KB."
        )
    return SpecResult(preset, width_px, height_px, size_kb, tuple(problems))


def image_dimensions(path: str | Path) -> tuple[int, int, str]:
    """Return width, height and format for a JPEG or PNG file, stdlib only."""
    data = Path(path).read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        width, height = struct.unpack(">II", data[16:24])
        return width, height, "png"
    if data.startswith(b"\xff\xd8"):
        index = 2
        while index + 9 < len(data):
            if data[index] != 0xFF:
                index += 1
                continue
            marker = data[index + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[index + 5 : index + 9])
                return width, height, "jpg"
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                index += 2
                continue
            length = struct.unpack(">H", data[index + 2 : index + 4])[0]
            index += 2 + length
    raise ValueError("Only JPEG and PNG images are supported.")


def check_image_file(preset_key: str, path: str | Path) -> SpecResult:
    file_path = Path(path)
    width, height, image_format = image_dimensions(file_path)
    size_kb = file_path.stat().st_size / 1024
    result = check_dimensions(preset_key, width, height, size_kb)
    if image_format not in result.preset.formats:
        problems = result.problems + (
            f"Format should be {' or '.join(result.preset.formats)}, found {image_format}.",
        )
        result = SpecResult(result.preset, width, height, size_kb, problems)
    return result
