import collections.abc
import typing

from . import consts
from genlayer_py.exceptions import GenLayerError
from genlayer_py.types import CalldataAddress


class DecodingError(GenLayerError, ValueError):
    pass


type Decoded = (
    None
    | int
    | CalldataAddress
    | bool
    | str
    | bytes
    | list[Decoded]
    | dict[str, Decoded]
)
"""
Type that represents what type is coerced to after ``decode . encode``
"""


def decode(
    mem0: collections.abc.Buffer,
    /,
    *,
    memview2bytes: typing.Callable[[memoryview], typing.Any] = bytes,
) -> Decoded:
    """
    Decodes calldata encoded bytes into python DSL

    Out of composite types it will contain only :py:class:`dict` and :py:class:`list`
    """
    mem: memoryview = memoryview(mem0)

    def fetch_mem(cnt: int) -> memoryview:
        nonlocal mem

        if len(mem) < cnt:
            raise DecodingError("unexpected end of memory")
        ret = mem[:cnt]
        mem = mem[cnt:]
        return ret

    def fetch_str(cnt: int) -> str:
        try:
            return str(fetch_mem(cnt), encoding="utf-8")
        except UnicodeDecodeError as e:
            raise DecodingError(f"invalid utf-8: {e}") from e

    def read_uleb128() -> int:
        nonlocal mem
        ret = 0
        off = 0
        while True:
            m = fetch_mem(1)[0]
            ret = ret | ((m & 0x7F) << off)
            if (m & 0x80) == 0:
                if m == 0 and off != 0:
                    raise DecodingError("most significant octet can not be zero")
                break
            off += 7
        return ret

    def impl() -> typing.Any:
        nonlocal mem
        code = read_uleb128()
        typ = code & 0x7
        if typ == consts.TYPE_SPECIAL:
            if code == consts.SPECIAL_NULL:
                return None
            if code == consts.SPECIAL_FALSE:
                return False
            if code == consts.SPECIAL_TRUE:
                return True
            if code == consts.SPECIAL_ADDR:
                return CalldataAddress(fetch_mem(CalldataAddress.SIZE))
            raise DecodingError(f"Unknown special {bin(code)} {hex(code)}")
        code = code >> 3
        if typ == consts.TYPE_PINT:
            return code
        elif typ == consts.TYPE_NINT:
            return -code - 1
        elif typ == consts.TYPE_BYTES:
            return memview2bytes(fetch_mem(code))
        elif typ == consts.TYPE_STR:
            return fetch_str(code)
        elif typ == consts.TYPE_ARR:
            ret_arr = []
            for _i in range(code):
                ret_arr.append(impl())
            return ret_arr
        elif typ == consts.TYPE_MAP:
            ret_dict: dict[str, typing.Any] = {}
            prev = None
            for _i in range(code):
                le = read_uleb128()
                key = fetch_str(le)
                if prev is not None:
                    if prev >= key:
                        raise DecodingError(
                            f"unordered calldata keys: `{prev}` >= `{key}`"
                        )
                prev = key
                if key in ret_dict:
                    raise DecodingError(f"duplicate calldata map key `{key}`")
                ret_dict[key] = impl()
            return ret_dict
        raise DecodingError(f"invalid type {typ}")

    res = impl()
    if len(mem) != 0:
        raise DecodingError(f"unparsed end {bytes(mem[:5])!r}... (decoded {res})")
    return res
