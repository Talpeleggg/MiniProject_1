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


RARE_MIN_COUNT = 10


def group_rare(series, min_count=RARE_MIN_COUNT, label="Other"):
    """Replace categories with fewer than `min_count` rows by `label`. Returns a new Series; no row is removed."""
    counts = series.value_counts()
    rare = counts[counts < min_count].index
    assert label not in set(series.unique()), f"{label!r} is already a category of this column"
    return series.where(~series.isin(rare), label)


def flag_near_duplicates(df, key_cols):
    """True for every row that shares all of `key_cols` with another row (here: every column except the price)."""
    return df.duplicated(subset=key_cols, keep=False)


SUSPICIOUS_RULES = {
    "small screen (<=13.3 in) but heavy (>2.5 kg)": lambda d: (d["Inches"] <= 13.3) & (d["Weight (kg)"] > 2.5),
    "large screen (>=17 in) but light (<1.5 kg)": lambda d: (d["Inches"] >= 17) & (d["Weight (kg)"] < 1.5),
    "Netbook with 16 GB RAM or more": lambda d: (d["TypeName"] == "Netbook") & (d["RAM (GB)"] >= 16),
    "Gaming/Workstation under 500 euro": lambda d: d["TypeName"].isin(["Gaming", "Workstation"]) & (d["Price (Euro)"] < 500),
    "32 GB RAM or more under 1000 euro": lambda d: (d["RAM (GB)"] >= 32) & (d["Price (Euro)"] < 1000),
}


def flag_suspicious(df):
    """Flag rows that break a physical or price plausibility rule. Rows are flagged, never removed.

    Returns (any_rule, per_rule) where `any_rule` is a Series of True/False and `per_rule` has a column per rule.
    """
    per_rule = pd.DataFrame({name: rule(df) for name, rule in SUSPICIOUS_RULES.items()})
    return per_rule.any(axis=1), per_rule
