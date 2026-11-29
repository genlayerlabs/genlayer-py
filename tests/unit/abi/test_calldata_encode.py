import dataclasses

import pytest

from genlayer_py.abi import calldata
from genlayer_py.types import CalldataAddress
from genlayer_py.utils.jsonifier import calldata_to_user_friendly_json


@dataclasses.dataclass
class Inner:
    x: int


@dataclasses.dataclass
class Outer:
    inner: Inner
    items: list


def test_special_values_round_trip():
    addr = CalldataAddress(b"\x01" * 20)
    encoded = calldata.encode([None, True, False, addr])
    assert encoded.hex() == "2500100818" + "01" * 20
    assert calldata.decode(encoded) == [None, True, False, addr]


def test_bytearray_encodes_as_bytes_not_list():
    assert calldata.encode(bytearray(b"\x01\x02")) == calldata.encode(b"\x01\x02")


def test_nested_dataclasses_encode_as_maps():
    value = Outer(inner=Inner(x=1), items=[Inner(x=2)])
    assert calldata.decode(calldata.encode(value)) == {
        "inner": {"x": 1},
        "items": [{"x": 2}],
    }


def test_dataclass_type_is_rejected():
    with pytest.raises(calldata.EncodingError):
        calldata.encode(Inner)


def test_dataclass_mixin_and_custom_encodable():
    @dataclasses.dataclass
    class Mixed(calldata.DataclassMixin):
        a: int

    class Custom(calldata.CalldataEncodable):
        def __to_calldata__(self):
            return "custom"

    assert calldata.decode(calldata.encode([Mixed(a=1), Custom()])) == [
        {"a": 1},
        "custom",
    ]


def test_default_hook_is_applied_recursively():
    def default(v):
        return str(v) if isinstance(v, float) else v

    assert calldata.decode(calldata.encode([1.5, {"k": 2.5}], default=default)) == [
        "1.5",
        {"k": "2.5"},
    ]


def test_jsonifier_handles_decoded_bytes():
    raw = bytearray(calldata.encode({"b": b"\xab"}))
    assert calldata_to_user_friendly_json(raw)["readable"] == '{"b":b#ab}'
