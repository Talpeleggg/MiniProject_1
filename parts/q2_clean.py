"""TEMPORARY helper module. Owner: Part 2.

Will hold: load_raw, clean (returns a new table, never changes the input), load_clean.

Other parts import from here. Do not write code here until the related decisions are made on the board.
At integration the functions are copied into the final notebook and this file is deleted.
"""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "laptop_price_dataset.csv"


def load_raw(path=None):
    """Read the laptop dataset exactly as it is in the file.

    The raw file is never modified. Every cleaning step lives in `clean()` and works on a copy.
    """
    return pd.read_csv(path or DATA_PATH)


OS_ALIASES = {"Mac OS X": "macOS"}

OS_FAMILY = {
    "Windows 10": "Windows", "Windows 7": "Windows", "Windows 10 S": "Windows",
    "macOS": "macOS", "Linux": "Linux", "Chrome OS": "Chrome OS", "Android": "Android", "No OS": "No OS",
}


def clean_opsys(opsys):
    """Unify aliases of the same operating system and add the OS family.

    Returns (OpSys_clean, OS_family) as two Series with the same index as the input.
    Only true aliases are merged: Windows versions are different products and stay separate.
    """
    clean = opsys.replace(OS_ALIASES)
    family = clean.map(OS_FAMILY)
    unmapped = sorted(clean[family.isna()].unique())
    assert not unmapped, f"operating systems without a family: {unmapped}"
    return clean, family


import re

DRIVE_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*(GB|TB)\s+(SSD|HDD|Flash Storage|Hybrid)")

STORAGE_ORDER = ["SSD", "HDD", "Flash Storage", "Hybrid"]

GB_PER_TB = 1000


def parse_memory(memory):
    """Parse one `Memory` string.

    Returns (storage_type, total_gb, has_ssd). The storage type is a canonical label of the drive types
    that are present, in a fixed order, for example "SSD + HDD". Two drives of the same type give one type
    ("SSD") and their capacities are added. Raises AssertionError for text it does not understand.
    """
    drives = DRIVE_PATTERN.findall(memory)
    assert drives, f"cannot parse Memory string: {memory!r}"
    leftover = DRIVE_PATTERN.sub("", memory).replace("+", "").strip()
    assert leftover == "", f"unrecognised text {leftover!r} in Memory string: {memory!r}"

    types = {drive_type for _, _, drive_type in drives}
    storage_type = " + ".join(t for t in STORAGE_ORDER if t in types)
    total_gb = sum(float(value) * (GB_PER_TB if unit == "TB" else 1) for value, unit, _ in drives)
    return storage_type, total_gb, "SSD" in types


def parse_memory_series(memory):
    """Apply `parse_memory` to a whole column. Returns a DataFrame with Storage_type, Storage_GB_total, has_SSD."""
    parsed = [parse_memory(m) for m in memory]
    return pd.DataFrame(parsed, columns=["Storage_type", "Storage_GB_total", "has_SSD"], index=memory.index)
