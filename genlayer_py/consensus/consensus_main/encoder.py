import time

from eth_abi.abi import encode as abi_encode
from eth_typing import HexStr
from web3 import Web3

from genlayer_py.abi import calldata
from genlayer_py.abi.transactions import serialize
from genlayer_py.consensus.consensus_main.legacy_abi import (
    LEGACY_ADD_TRANSACTION_ARGUMENT_TYPES,
    LEGACY_ADD_TRANSACTION_SELECTOR,
)
from genlayer_py.contracts.utils import make_calldata_object
from genlayer_py.transactions.fees import (
    TransactionFeeOptions,
    encode_fee_aware_add_transaction_data,
    normalize_transaction_fees,
)
from genlayer_py.types import CalldataEncodable


def encode_add_transaction_data(
    sender_address: str,
    recipient_address: str,
    num_of_initial_validators: int,
    max_rotations: int,
    tx_data: HexStr,
    valid_until: int = 0,
    user_value: int = 0,
    salt_nonce: int = 0,
    fees: TransactionFeeOptions | None = None,
    fee_aware: bool = False,
) -> HexStr:
    """Uses the fee-aware shape when ``fee_aware``, ``user_value`` or ``fees`` need it.

    In that shape ``valid_until=0`` means one hour from now.
    """
    w3 = Web3()
    transaction_fees = normalize_transaction_fees(fees)

    if (
        fee_aware
        or user_value != 0
        or transaction_fees["requires_fee_aware_transaction"]
    ):
        return encode_fee_aware_add_transaction_data(
            sender_address=sender_address,
            recipient_address=recipient_address,
            num_of_initial_validators=num_of_initial_validators,
            max_rotations=max_rotations,
            tx_data=tx_data,
            valid_until=valid_until or int(time.time()) + 3600,
            salt_nonce=salt_nonce,
            user_value=user_value,
            transaction_fees=transaction_fees,
        )

    add_transaction_args = [
        sender_address,
        recipient_address,
        num_of_initial_validators,
        max_rotations,
        w3.to_bytes(hexstr=tx_data),
        valid_until,
    ]

    params = abi_encode(
        LEGACY_ADD_TRANSACTION_ARGUMENT_TYPES,
        add_transaction_args,
    )
    return HexStr("0x" + LEGACY_ADD_TRANSACTION_SELECTOR + params.hex())


def encode_tx_data_call(
    function_name: str,
    leader_only: bool,
    args: list[CalldataEncodable] | None = None,
    kwargs: dict[str, CalldataEncodable] | None = None,
) -> HexStr:
    data = [
        calldata.encode(
            make_calldata_object(method=function_name, args=args, kwargs=kwargs)
        ),
        leader_only,
    ]
    return serialize(data)


def encode_tx_data_deploy(
    code: str | bytes,
    leader_only: bool,
    args: list[CalldataEncodable] | None = None,
    kwargs: dict[str, CalldataEncodable] | None = None,
) -> HexStr:
    data = [
        code,
        calldata.encode(make_calldata_object(method=None, args=args, kwargs=kwargs)),
        leader_only,
    ]
    return serialize(data)
