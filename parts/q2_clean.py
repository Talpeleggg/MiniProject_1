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


import numpy as np

CPU_TIERS = ["Core i3", "Core i5", "Core i7", "Other"]
DEDICATED_GPU_COMPANIES = ["Nvidia", "AMD"]
KNOWN_GPU_COMPANIES = ["Intel", "Nvidia", "AMD", "ARM"]


def screen_pixels(resolution):
    """Number of pixels (width x height) taken from the end of the ScreenResolution text."""
    width_height = resolution.str.extract(r"(\d+)x(\d+)\s*$").astype(float)
    assert width_height.notna().all().all(), "a ScreenResolution without a WxH resolution at the end"
    return (width_height[0] * width_height[1]).astype(int)


def has_touchscreen(resolution):
    """True when the ScreenResolution text mentions a touchscreen."""
    return resolution.str.contains("Touchscreen", regex=False)


def cpu_tier(cpu_type):
    """Processor tier: Core i3 / Core i5 / Core i7, and Other for everything else."""
    tier = cpu_type.str.extract(r"^(Core i[3579])")[0].fillna("Other")
    unexpected = sorted(set(tier) - set(CPU_TIERS))
    assert not unexpected, f"unexpected CPU tiers: {unexpected}"
    return tier


def log_price(price):
    """Natural logarithm of the price in euro (the price must be positive)."""
    assert (price > 0).all(), "log needs positive prices"
    return np.log(price)


def dedicated_gpu(gpu_company):
    """True for a Nvidia or AMD graphics card, False for Intel or ARM (integrated graphics).

    This is an approximation by company: some AMD cards are integrated graphics. It is stated as a limitation.
    """
    unknown = sorted(set(gpu_company) - set(KNOWN_GPU_COMPANIES))
    assert not unknown, f"unknown GPU companies: {unknown}"
    return gpu_company.isin(DEDICATED_GPU_COMPANIES)
