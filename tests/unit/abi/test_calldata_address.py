import operator
from typing import Any, cast

import pytest

from genlayer_py import CalldataAddress

LOW = CalldataAddress(bytes(20))
HIGH = CalldataAddress(b"\xff" * 20)


@pytest.mark.parametrize(
    "op", [operator.lt, operator.le, operator.gt, operator.ge], ids=lambda o: o.__name__
)
def test_ordering_against_foreign_type_raises_type_error(op):
    with pytest.raises(TypeError):
        op(LOW, b"\x00" * 20)


def test_ordering_between_addresses():
    assert LOW < HIGH
    assert LOW <= HIGH
    assert HIGH > LOW
    assert HIGH >= LOW
    assert sorted([HIGH, LOW]) == [LOW, HIGH]


def test_equality_against_foreign_type_is_false():
    assert bytes(20) != LOW
    assert CalldataAddress(bytes(20)) == LOW


@pytest.mark.parametrize("val", ["0x00", bytes(19), "not base64 at all!!"], ids=repr)
def test_invalid_address_raises_value_error(val):
    with pytest.raises(ValueError):
        CalldataAddress(val)


def test_int_is_not_an_address():
    with pytest.raises(ValueError):
        CalldataAddress(cast(Any, 20))


def test_base64_with_junk_characters_is_rejected():
    assert CalldataAddress("A" * 27 + "=") == LOW
    with pytest.raises(ValueError):
        CalldataAddress("AAAA!" + "A" * 23 + "=")
