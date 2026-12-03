#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Summary statistics for a list of numbers."""

import math
import statistics
from typing import Iterable, List, Tuple


def parse_numbers(tokens: Iterable[str]) -> List[float]:
    """Turn text tokens into floats. The first bad token is an error."""
    values = []
    for token in tokens:
        try:
            value = float(token)
        except ValueError:
            raise ValueError(f"'{token}' is not a number") from None
        if not math.isfinite(value):
            raise ValueError(f"'{token}' is not a finite number")
        values.append(value)
    return values


def percentile(ordered: List[float], percent: float) -> float:
    """Percentile of an already sorted list, by linear interpolation."""
    if not ordered:
        raise ValueError("no numbers given")
    rank = (len(ordered) - 1) * percent / 100
    low = math.floor(rank)
    high = math.ceil(rank)
    weight = rank - low
    return ordered[low] + (ordered[high] - ordered[low]) * weight


def summarize(values: List[float]) -> List[Tuple[str, float]]:
    """Count, sum, extremes, averages and spread, as (label, value) rows."""
    if not values:
        raise ValueError("no numbers given")
    ordered = sorted(values)
    total = math.fsum(ordered)
    return [
        ("count", float(len(ordered))),
        ("sum", total),
        ("min", ordered[0]),
        ("max", ordered[-1]),
        ("mean", total / len(ordered)),
        ("median", percentile(ordered, 50)),
        ("stdev", statistics.stdev(ordered) if len(ordered) > 1 else 0.0),
        ("p95", percentile(ordered, 95)),
        ("p99", percentile(ordered, 99)),
    ]


def format_value(value: float) -> str:
    """Whole numbers without a decimal point, the rest with 6 digits."""
    if value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.6g}"
