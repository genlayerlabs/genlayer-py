from typing import Any

import rlp
from eth_typing import HexStr
from eth_utils.conversions import to_hex


def serialize(data: Any) -> HexStr:
    serialized_data = rlp.encode(data)
    return to_hex(serialized_data)
