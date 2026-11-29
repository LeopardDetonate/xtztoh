# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Streaming artifact fingerprints without materializing whole datasets."""

import hashlib
from pathlib import Path


def file_digest(path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()
