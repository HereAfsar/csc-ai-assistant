import struct

from csc_ai_assistant.specs import check_dimensions, check_image_file, image_dimensions


def test_nsdl_photo_passes_at_exact_size():
    result = check_dimensions("nsdl_photo", 197, 276, 42)
    assert result.ok
    assert result.problems == ()


def test_nsdl_photo_fails_when_too_large():
    result = check_dimensions("nsdl_photo", 413, 531, 180)
    assert not result.ok
    assert len(result.problems) == 3


def test_png_dimensions_are_read(tmp_path):
    png = tmp_path / "photo.png"
    header = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR" + struct.pack(">II", 197, 276)
    png.write_bytes(header + b"\x00" * 32)
    assert image_dimensions(png) == (197, 276, "png")
    result = check_image_file("nsdl_photo", png)
    assert not result.ok
    assert any("Format" in problem for problem in result.problems)
