import collections.abc
import json

from genlayer_py.types import CalldataAddress

from .encoder import CalldataEncodable, Encodable, EncodingError, Raw


def to_str(d: Encodable, /) -> str:
    """
    Transforms calldata DSL into human readable json-like format, should be used for debug purposes only
    """
    buf: list[str] = []

    def impl(d: Encodable, /) -> None:
        if d is None:
            buf.append("null")
        elif d is True:
            buf.append("true")
        elif d is False:
            buf.append("false")
        elif isinstance(d, str):
            buf.append(json.dumps(d))
        elif isinstance(d, Raw):
            buf.append("raw#")
            buf.append(d.data.hex())
        elif isinstance(d, collections.abc.Buffer):
            buf.append("b#")
            buf.append(bytes(d).hex())
        elif isinstance(d, int):
            buf.append(str(d))
        elif isinstance(d, CalldataAddress):
            buf.append("addr#")
            buf.append(d.as_bytes.hex())
        elif isinstance(d, collections.abc.Mapping):
            buf.append("{")
            comma = False
            for k, v in d.items():
                if comma:
                    buf.append(",")
                comma = True
                buf.append(json.dumps(k))
                buf.append(":")
                impl(v)
            buf.append("}")
        elif isinstance(d, collections.abc.Sequence):
            buf.append("[")
            comma = False
            for v in d:
                if comma:
                    buf.append(",")
                comma = True
                impl(v)
            buf.append("]")
        elif isinstance(d, CalldataEncodable):
            impl(d.__to_calldata__())
        else:
            raise EncodingError(f"can't encode {d} to calldata")

    impl(d)
    return "".join(buf)
