"""Bounded raster header validation without additional HA dependencies.

This is not a full image decoder or malware scanner. The UI re-encodes uploads
as PNG; the API accepts only bounded PNG/JPEG/WebP raster containers.
"""
import struct
import zlib

MAX_DIMENSION = 4096
MAX_PIXELS = 16_000_000


def _dimensions(width, height):
    return 0 < width <= MAX_DIMENSION and 0 < height <= MAX_DIMENSION and width * height <= MAX_PIXELS


def _png(data):
    if len(data) < 45 or data[12:16] != b"IHDR" or int.from_bytes(data[8:12], "big") != 13:
        return False
    if not _dimensions(*struct.unpack_from(">II", data, 16)):
        return False
    offset = 8
    has_data = False
    while offset + 12 <= len(data):
        length = int.from_bytes(data[offset:offset+4], "big")
        end = offset + 12 + length
        if end > len(data):
            return False
        kind = data[offset+4:offset+8]
        if zlib.crc32(data[offset+4:end-4]) != int.from_bytes(data[end-4:end], "big"):
            return False
        if kind == b"IDAT" and length:
            has_data = True
        if kind == b"IEND":
            return has_data and length == 0 and end == len(data)
        offset = end
    return False


def _jpeg(data):
    if not data.endswith(b"\xff\xd9"):
        return False
    offset = 2
    dimensions = False
    while offset < len(data):
        if data[offset] != 255:
            return False
        while offset < len(data) and data[offset] == 255:
            offset += 1
        if offset >= len(data):
            return False
        marker = data[offset]; offset += 1
        if marker in (0xD8, 0xD9, 0x00):
            return False
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:
            continue
        if offset + 2 > len(data):
            return False
        size = int.from_bytes(data[offset:offset+2], "big")
        if size < 2 or offset + size > len(data):
            return False
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if size < 8:
                return False
            height, width = struct.unpack_from(">HH", data, offset+3)
            dimensions = _dimensions(width, height)
            if not dimensions:
                return False
        if marker == 0xDA:
            return dimensions and offset + size < len(data)-2
        offset += size
    return False


def _webp(data):
    if len(data) < 20 or int.from_bytes(data[4:8], "little") + 8 != len(data):
        return False
    offset = 12
    canvas = None
    image = False
    while offset + 8 <= len(data):
        kind = data[offset:offset+4]
        size = int.from_bytes(data[offset+4:offset+8], "little")
        start = offset+8
        end = start+size
        if end + (size & 1) > len(data):
            return False
        part = data[start:end]
        if kind == b"VP8X":
            if size != 10 or part[0] & 2:  # no animated containers
                return False
            canvas = (1+int.from_bytes(part[4:7], "little"), 1+int.from_bytes(part[7:10], "little"))
            if not _dimensions(*canvas):
                return False
        elif kind == b"VP8 ":
            if size < 10 or part[3:6] != b"\x9d\x01\x2a":
                return False
            width, height = struct.unpack_from("<HH", part, 6)
            image = _dimensions(width & 0x3fff, height & 0x3fff)
            if not image:
                return False
        elif kind == b"VP8L":
            if size < 5 or part[0] != 0x2f:
                return False
            bits = int.from_bytes(part[1:5], "little")
            image = _dimensions((bits & 0x3fff)+1, ((bits >> 14)&0x3fff)+1)
            if not image:
                return False
        elif kind in (b"ANIM", b"ANMF"):
            return False
        offset = end+(size&1)
    return image and offset == len(data)


def validated_raster(data):
    """Return a safe raster extension or None; never infer type from file name."""
    if not isinstance(data, bytes) or len(data) > 4 * 1024 * 1024:
        return None
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png" if _png(data) else None
    if data.startswith(b"\xff\xd8\xff"):
        return "jpg" if _jpeg(data) else None
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "webp" if _webp(data) else None
    return None
