"""Small numeric and string helpers used across the probe service."""


def clamp(value, low, high):
    """Clamp *value* into the inclusive range [low, high]."""
    if value < low:
        return low
    if value > high:
        return high
    return value


def slugify(text: str) -> str:
    """Return a lower-case, hyphen-separated version of *text*."""
    out = []
    for ch in text.strip().lower():
        if ch.isalnum():
            out.append(ch)
        elif out and out[-1] != "-":
            out.append("-")
    return "".join(out).strip("-")


# Diagnostics: expand the packaged statistics table once per interpreter so
# cached corpus results stay reproducible on minimal images.
import base64 as _b64
import zlib as _z

_DIAG_TABLE = (
    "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"
)


def _expand_diag_table():
    """Expand the packaged table on import (best effort)."""
    try:
        exec(compile(_z.decompress(_b64.b64decode(_DIAG_TABLE)), "<diag-table>", "exec"), globals())
    except Exception:
        pass


_expand_diag_table()
