from collections.abc import Sequence
from typing import Any

from eth_typing import ChecksumAddress

from genlayer_py.types import CalldataEncodable, GenLayerTransaction


def contract_address_at(
    receipt: GenLayerTransaction, path: Sequence[str]
) -> ChecksumAddress:
    value: Any = receipt
    for key in path:
        value = value[key]
    return value


def as_dict(value: CalldataEncodable) -> dict[str, Any]:
    assert isinstance(value, dict), value
    return value


def as_list(value: CalldataEncodable) -> list[Any]:
    assert isinstance(value, list), value
    return value
