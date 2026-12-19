"""Tests for pickling and copying calculator errors."""

import copy
import pickle

import pytest

from calculator.errors import DivisionByZeroError


def test_division_by_zero_error_pickle_round_trip():
    error = DivisionByZeroError()
    restored = pickle.loads(pickle.dumps(error))
    assert type(restored) is DivisionByZeroError
    assert str(restored) == "division by zero"
    assert restored.args == ("division by zero",)


def test_division_by_zero_error_copy():
    error = DivisionByZeroError()
    for clone in (copy.copy(error), copy.deepcopy(error)):
        assert type(clone) is DivisionByZeroError
        assert clone is not error
        assert str(clone) == "division by zero"
        assert clone.args == ("division by zero",)


def test_division_by_zero_error_remains_raisable_after_unpickle():
    restored = pickle.loads(pickle.dumps(DivisionByZeroError()))
    with pytest.raises(DivisionByZeroError, match="^division by zero$"):
        raise restored
