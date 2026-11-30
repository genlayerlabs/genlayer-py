import array

from genlayer_py.abi import calldata

# Same corpus as genvm's genlayer-py-std and Rust calldata crate, so the encoders cannot silently diverge
CORPUS = [
    (0, "01"),
    (-1, "02"),
    (2**64, "81808080808080808010"),
    (-(2**64), "faffffffffffffffff0f"),
    ("", "04"),
    ("hello", "2c68656c6c6f"),
    (bytes([1, 2, 3]), "1b010203"),
    ({"z": 1, "aa": 2}, "1602616111017a09"),
    ({"": None, "a": [1, 2, {"b": False}]}, "16000001611d09110e016208"),
]


def test_calldata_corpus_encode():
    for value, expected in CORPUS:
        assert (
            calldata.encode(value).hex() == expected
        ), f"encoding mismatch for {value!r}"


def test_calldata_corpus_decode_roundtrip():
    for value, expected in CORPUS:
        assert (
            calldata.decode(bytes.fromhex(expected)) == value
        ), f"roundtrip mismatch for {value!r}"


def test_memoryview_roundtrip_as_bytes():
    value = memoryview(b"abc")
    decoded = calldata.decode(calldata.encode(value))
    assert type(decoded) is bytes
    assert decoded == value.tobytes()


def test_buffer_roundtrip_as_bytes():
    value = array.array("I", [0x12345678])
    assert calldata.decode(calldata.encode(value)) == value.tobytes()
