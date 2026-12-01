from __future__ import annotations

from typing import TYPE_CHECKING

from eth_typing import (
    Address,
    ChecksumAddress,
)
from hexbytes import HexBytes
from web3.types import ENS, BlockIdentifier, Nonce

from genlayer_py.chains.utils import is_studio_chain
from genlayer_py.exceptions import GenLayerError
from genlayer_py.provider.provider import rpc_result

if TYPE_CHECKING:
    from genlayer_py.client import GenLayerClient


def fund_account(
    self: GenLayerClient, address: Address | ChecksumAddress | ENS, amount: int
) -> HexBytes:
    if not is_studio_chain(self.chain):
        raise GenLayerError("Account funding is only supported on Studio networks")
    try:
        response = self.provider.make_request(
            method="sim_fundAccount",
            params=[address, amount],
        )
        return HexBytes(rpc_result(response))
    except Exception as e:
        raise GenLayerError(str(e)) from e


def get_current_nonce(
    self: GenLayerClient,
    address: Address | ChecksumAddress | ENS | None = None,
    block_identifier: BlockIdentifier | None = None,
) -> Nonce:
    """Defaults to the connected account and the ``pending`` block."""
    if address is None:
        if self.local_account is None:
            raise GenLayerError("No address provided and no account is connected")
        address = self.local_account.address
    # Include locally pending transactions by default so consecutive
    # submissions do not reuse the same nonce before the first is mined.
    resolved_block_identifier = (
        "pending" if block_identifier is None else block_identifier
    )
    return self.w3.eth.get_transaction_count(address, resolved_block_identifier)
