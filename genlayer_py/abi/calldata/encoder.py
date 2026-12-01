import abc
import collections.abc
import dataclasses
import typing

from genlayer_py.exceptions import GenLayerError
from genlayer_py.types import CalldataAddress

from . import consts


class EncodingError(GenLayerError, TypeError):
    pass


class CalldataEncodable(metaclass=abc.ABCMeta):
    """
    Abstract class to support calldata encoding for custom types
    """

    __slots__ = ()

    @abc.abstractmethod
    def __to_calldata__(self) -> "Encodable":
        """
        Override this method to return calldata-compatible type

        .. warning::
            returning ``self`` may lead to an infinite loop or an exception
        """
        raise NotImplementedError()


class DataclassMixin(CalldataEncodable):
    """
    Mixin for dataclasses: encodes as a map of field name to field value
    """

    __slots__ = ()

    def __to_calldata__(self) -> "Encodable":
        if not dataclasses.is_dataclass(self):
            raise EncodingError(f"expected dataclass instance, got {self!r:.20}")
        return {f.name: getattr(self, f.name) for f in dataclasses.fields(self)}


class Raw:
    """
    Already encoded calldata, spliced into the output verbatim

    Deliberately not a dataclass: the default ``encode`` parameter transform
    expands any dataclass instance into a map, which is the one thing this
    wrapper must not become

    .. warning::
        nothing checks that ``data`` is well formed; a malformed blob produces
        calldata that fails to decode
    """

    __slots__ = ("data",)

    def __init__(self, data: bytes):
        self.data = data

    def __repr__(self) -> str:
        return f"Raw({self.data!r})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Raw) and self.data == other.data

    def __hash__(self) -> int:
        return hash(self.data)


type Encodable = (
    int
    | str
    | CalldataAddress
    | bool
    | bytes
    | collections.abc.Buffer
    | Raw
    | collections.abc.Sequence[Encodable]
    | collections.abc.Mapping[str, Encodable]
    | CalldataEncodable
    | None
)
"""
Type that can be encoded into calldata
"""

type EncodableWithDefault[T] = Encodable | T
"""
Type that can be encoded into calldata, provided ``default`` function ``T -> Encodable``
"""


def encode_default_parameter(b, /):
    if isinstance(b, CalldataEncodable):
        return b
    if not dataclasses.is_dataclass(b):
        return b
    if isinstance(b, type):
        raise EncodingError(f"expected dataclass instance, got type {b!r}")

    return {field.name: getattr(b, field.name) for field in dataclasses.fields(b)}


def encode[T](
    x: EncodableWithDefault[T],
    /,
    *,
    default: typing.Callable[
        [EncodableWithDefault[T]], Encodable
    ] = encode_default_parameter,
) -> bytes:
    """
    Encodes python object into calldata bytes

    :param default: function to be applied to each object recursively, it must return object encodable to calldata

    .. warning::
        All composite types in the end are coerced to :py:class:`dict` and :py:class:`list`, so custom type information is *not* preserved.
        Such types include:

        #. :py:class:`CalldataEncodable`
        #. :py:mod:`dataclasses`
    """
    mem = bytearray()

    def append_uleb128(i):
        if i < 0:
            raise ValueError(f"uleb128 requires non-negative integer, got {i}")
        if i == 0:
            mem.append(0)
        while i > 0:
            cur = i & 0x7F
            i = i >> 7
            if i > 0:
                cur |= 0x80
            mem.append(cur)

    def impl_dict(b: collections.abc.Mapping):
        keys = list(b.keys())
        keys.sort()
        le = len(keys)
        le = (le << 3) | consts.TYPE_MAP
        append_uleb128(le)
        for k in keys:
            try:
                if not isinstance(k, str):
                    raise EncodingError(f"key is not string {type(k).__qualname__}")
                bts = k.encode("utf-8")
                append_uleb128(len(bts))
                mem.extend(bts)
                impl(b[k])
            except BaseException as e:
                e.add_note(f"key {k!r}")
                raise

    def impl(b: EncodableWithDefault[T]):
        b = default(b)
        if isinstance(b, CalldataEncodable):
            b = b.__to_calldata__()
        if b is None:
            mem.append(consts.SPECIAL_NULL)
        elif b is True:
            mem.append(consts.SPECIAL_TRUE)
        elif b is False:
            mem.append(consts.SPECIAL_FALSE)
        elif isinstance(b, int):
            if b >= 0:
                b = (b << 3) | consts.TYPE_PINT
                append_uleb128(b)
            else:
                b = -b - 1
                b = (b << 3) | consts.TYPE_NINT
                append_uleb128(b)
        elif isinstance(b, CalldataAddress):
            mem.append(consts.SPECIAL_ADDR)
            mem.extend(b.as_bytes)
        elif isinstance(b, Raw):
            mem.extend(b.data)
        elif isinstance(b, collections.abc.Buffer):
            b = bytes(b)
            lb = len(b)
            lb = (lb << 3) | consts.TYPE_BYTES
            append_uleb128(lb)
            mem.extend(b)
        elif isinstance(b, str):
            b = b.encode("utf-8")
            lb = len(b)
            lb = (lb << 3) | consts.TYPE_STR
            append_uleb128(lb)
            mem.extend(b)
        elif isinstance(b, collections.abc.Sequence):
            lb = len(b)
            lb = (lb << 3) | consts.TYPE_ARR
            append_uleb128(lb)
            for x in b:
                impl(x)
        elif isinstance(b, collections.abc.Mapping):
            impl_dict(b)
        else:
            raise EncodingError(f"not calldata encodable {b!r}: {type(b).__qualname__}")

    impl(x)
    return bytes(mem)
