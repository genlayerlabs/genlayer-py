import pytest

from genlayer_py.abi import calldata
from genlayer_py.exceptions import GenLayerError


@pytest.mark.parametrize(
    "hex_data",
    [
        pytest.param("8100", id="non-canonical uleb128"),
        pytest.param("16017a09016109", id="unordered keys"),
        pytest.param("16016109016109", id="duplicate keys"),
        pytest.param("1301", id="truncated bytes"),
        pytest.param("80", id="truncated uleb128"),
        pytest.param("0101", id="trailing data"),
        pytest.param("07", id="invalid type"),
        pytest.param("0cff", id="invalid utf-8 string"),
        pytest.param("0e01ff01", id="invalid utf-8 key"),
    ],
)
def test_malformed_calldata_is_rejected(hex_data):
    with pytest.raises(calldata.DecodingError) as exc:
        calldata.decode(bytes.fromhex(hex_data))
    assert isinstance(exc.value, GenLayerError)


def test_decoded_bytes_are_bytes_and_printable():
    decoded = calldata.decode(calldata.encode({"b": b"\x01\x02"}))
    assert isinstance(decoded, dict)
    assert type(decoded["b"]) is bytes
    assert calldata.to_str(decoded) == '{"b":b#0102}'


def test_non_string_key_is_rejected_with_key_note():
    with pytest.raises(calldata.EncodingError) as exc:
        calldata.encode({"a": {1: 2}})
    assert "key 'a'" in exc.value.__notes__
