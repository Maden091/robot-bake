"""Entrypoint for 'One Image: A Friendly Robot Trying to Bake Bread'.

Validates robot-bake.png using only the Python standard library (signature,
IHDR 1024x1024 dimensions, chunk CRCs, IDAT presence, and IEND termination)
and exports a copy to MAKEFUN_OUTPUT_DIR (or /output) on a best-effort basis.
"""

from __future__ import annotations

import os
import shutil
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
IMAGE_NAME = "robot-bake.png"
CHANNELS_BY_COLOR_TYPE = {0: 1, 2: 3, 4: 2, 6: 4}


def validate_png(path: Path) -> tuple[int, int, int]:
    """Validate PNG structure, IHDR fields, CRCs, and IDAT zlib stream.

    Returns (width, height, size_bytes).
    """
    if not path.is_file():
        raise ValueError(f"Missing image file: {path}")

    data = path.read_bytes()
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("Invalid PNG signature")

    offset = 8
    total = len(data)
    width = 0
    height = 0
    bit_depth = 0
    color_type = 0
    interlace = 0
    saw_ihdr = False
    idat_chunks: list[bytes] = []
    idat_finished = False
    saw_iend = False

    while offset < total:
        if offset + 12 > total:
            raise ValueError(f"Truncated PNG chunk header at offset {offset}")

        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        chunk_end = offset + 8 + length
        crc_end = chunk_end + 4

        if crc_end > total:
            raise ValueError(f"Truncated PNG chunk {chunk_type!r} at offset {offset}")

        chunk_data = data[offset + 8 : chunk_end]
        expected_crc = struct.unpack(">I", data[chunk_end:crc_end])[0]
        actual_crc = zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF
        if actual_crc != expected_crc:
            raise ValueError(
                f"CRC mismatch in {chunk_type!r}: got {actual_crc:#010x}, "
                f"expected {expected_crc:#010x}"
            )

        if not saw_ihdr:
            if chunk_type != b"IHDR" or length != 13:
                raise ValueError("First PNG chunk must be a 13-byte IHDR")
            (
                width,
                height,
                bit_depth,
                color_type,
                compression,
                filter_method,
                interlace,
            ) = struct.unpack(">IIBBBBB", chunk_data)
            if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
                raise ValueError(
                    f"Expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
                )
            if compression != 0 or filter_method != 0 or interlace not in (0, 1):
                raise ValueError(
                    f"Invalid IHDR flags: compression={compression}, "
                    f"filter={filter_method}, interlace={interlace}"
                )
            if bit_depth not in (1, 2, 4, 8, 16) or color_type not in (0, 2, 3, 4, 6):
                raise ValueError(
                    f"Unsupported IHDR format: bit_depth={bit_depth}, color_type={color_type}"
                )
            saw_ihdr = True
        elif chunk_type == b"IHDR":
            raise ValueError("Duplicate IHDR chunk")
        elif chunk_type == b"IDAT":
            if idat_finished:
                raise ValueError("Non-contiguous IDAT chunk")
            if length > 0:
                idat_chunks.append(chunk_data)
        elif chunk_type == b"IEND":
            if length != 0:
                raise ValueError("IEND chunk must have length 0")
            saw_iend = True
            offset = crc_end
            break
        else:
            if idat_chunks:
                idat_finished = True

        offset = crc_end

    if not saw_ihdr:
        raise ValueError("PNG missing IHDR chunk")
    if not idat_chunks:
        raise ValueError("PNG missing non-empty IDAT chunk")
    if not saw_iend:
        raise ValueError("PNG missing IEND chunk")
    if offset != total:
        raise ValueError(f"Unexpected {total - offset} trailing byte(s) after IEND")

    try:
        raw_pixels = zlib.decompress(b"".join(idat_chunks))
    except zlib.error as exc:
        raise ValueError(f"Corrupt IDAT zlib stream: {exc}") from exc

    if interlace == 0 and bit_depth >= 8 and color_type in CHANNELS_BY_COLOR_TYPE:
        channels = CHANNELS_BY_COLOR_TYPE[color_type]
        expected_raw = height * (1 + width * channels * (bit_depth // 8))
        if len(raw_pixels) != expected_raw:
            raise ValueError(
                f"Decompressed IDAT length mismatch: got {len(raw_pixels)}, "
                f"expected {expected_raw}"
            )

    return width, height, total


def export_image(src: Path) -> tuple[Path, bool, str]:
    """Copy image to MAKEFUN_OUTPUT_DIR or /output best-effort."""
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(out_dir_env) if out_dir_env else Path("/output")
    dst = out_dir / IMAGE_NAME
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)
        return dst, True, ""
    except OSError as exc:
        return dst, False, str(exc)


def main() -> int:
    image_path = Path(__file__).resolve().parent / IMAGE_NAME
    try:
        width, height, size_bytes = validate_png(image_path)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    dst, exported, err = export_image(image_path)
    if exported:
        print(
            f"OK: {IMAGE_NAME} valid ({width}x{height} PNG, {size_bytes} bytes) -> {dst}"
        )
    else:
        print(
            f"OK: {IMAGE_NAME} valid ({width}x{height} PNG, {size_bytes} bytes) "
            f"(export to {dst} skipped: {err})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
