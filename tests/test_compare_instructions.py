# Copyright 2009-2026 Joshua Bronson. All rights reserved.
#
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Tests for the ``./compare_instructions.py`` script."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


SCRIPT = Path(__file__).parent.parent / 'compare_instructions.py'
SPEC = importlib.util.spec_from_file_location('compare_instructions', SCRIPT)
assert SPEC is not None
assert SPEC.loader is not None
compare_instructions = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(compare_instructions)


def test_compare_reports_a_regression() -> None:
    state, summary, report = compare_instructions.compare(
        {'a': 100, 'b': 50}, {'a': 120, 'b': 50}, threshold=5.0, total_threshold=2.0
    )
    assert state == 'regression'
    assert '1 of 2 benchmarks regressed' in summary
    assert '`a` | 100 | 120 | +20.00%' in report


def test_compare_raises_when_the_runs_share_no_benchmark_names() -> None:
    with pytest.raises(ValueError, match='no benchmark names'):
        compare_instructions.compare({'old_name': 100}, {'new_name': 120}, threshold=5.0, total_threshold=2.0)
