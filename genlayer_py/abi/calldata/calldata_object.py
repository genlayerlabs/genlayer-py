from __future__ import annotations

from typing import TYPE_CHECKING

# genlayer_py.types imports this module back through the consensus decoders
if TYPE_CHECKING:
    from genlayer_py.types import CalldataEncodable


def make_calldata_object(
    method: str | None = None,
    args: list[CalldataEncodable] | None = None,
    kwargs: dict[str, CalldataEncodable] | None = None,
) -> CalldataEncodable:
    ret: dict[str, CalldataEncodable] = {}
    if method is not None:
        ret[""] = method
    if args is not None and len(args) > 0:
        ret["args"] = args
    if kwargs is not None and isinstance(kwargs, dict) and kwargs:
        ret["kwargs"] = kwargs
    return ret
