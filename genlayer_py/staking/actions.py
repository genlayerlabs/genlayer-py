"""Staking actions for GenLayerClient.

Mirrors the genlayer-js StakingActions module. All methods operate on
the Staking contract at `chain.staking_contract["address"]` except the
validator-wallet-only writes (validatorDeposit, validatorExit), which
route through the ValidatorWallet so msg.sender on Staking is the
wallet contract — not the operator EOA — per the on-chain sender check.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional, Union

from eth_account.signers.local import LocalAccount
from eth_typing import Address, ChecksumAddress
from hexbytes import HexBytes

from genlayer_py.consensus.abi import ADDRESS_MANAGER_ABI
from genlayer_py.exceptions import GenLayerError
from genlayer_py.staking.abi import STAKING_ABI, VALIDATOR_WALLET_ABI
from genlayer_py.staking.operator_registration import (
    OperatorRegistrationContext,
    OperatorRegistrationProof,
    verify_operator_registration,
)

if TYPE_CHECKING:
    from genlayer_py.client import GenLayerClient


AddressLike = Union[Address, ChecksumAddress, str]

ZERO_ADDRESS = "0x0000000000000000000000000000000000000000"

# The joined validator registry is only readable in slices: committee capacity
# is 1,543 and an address[] that long overruns the return-size limit. 64 is the
# size the paged reads are written around, and the one genlayer-node uses for
# the same walk.
VALIDATORS_JOINED_PAGE_SIZE = 64


def _require_staking(self: "GenLayerClient") -> ChecksumAddress:
    if self.chain.staking_contract is None:
        raise GenLayerError(
            "staking_contract not configured for this chain — set chain.staking_contract"
        )
    return self.w3.to_checksum_address(self.chain.staking_contract["address"])


def _staking(self: "GenLayerClient"):
    return self.w3.eth.contract(address=_require_staking(self), abi=STAKING_ABI)


def _wallet(self: "GenLayerClient", validator: AddressLike):
    return self.w3.eth.contract(
        address=self.w3.to_checksum_address(validator), abi=VALIDATOR_WALLET_ABI
    )


def _sender(self: "GenLayerClient", account: Optional[LocalAccount]) -> LocalAccount:
    acct = account or self.local_account
    if acct is None:
        raise GenLayerError("No account provided and client has no local_account")
    return acct


def _send(
    self: "GenLayerClient",
    account: LocalAccount,
    tx: dict,
) -> HexBytes:
    """Sign and broadcast a prepared transaction dict."""
    signed = account.sign_transaction(tx)
    return self.w3.eth.send_raw_transaction(signed.raw_transaction)


def _build(
    self: "GenLayerClient",
    account: LocalAccount,
    to: ChecksumAddress,
    data: bytes,
    value: int = 0,
    gas: Optional[int] = None,
) -> dict:
    tx = {
        "from": account.address,
        "to": to,
        "data": data,
        "value": value,
        "nonce": self.w3.eth.get_transaction_count(account.address),
        "chainId": self.chain.id,
    }
    # Lean on the node's eth_estimateGas unless caller overrode it.
    tx["gas"] = gas if gas is not None else self.w3.eth.estimate_gas(tx) * 2
    tx["gasPrice"] = self.w3.eth.gas_price
    return tx


# ─── read methods ─────────────────────────────────────────────────────


def epoch(self: "GenLayerClient") -> int:
    return _staking(self).functions.epoch().call()


def active_validators(self: "GenLayerClient") -> List[ChecksumAddress]:
    """Return validators that are currently eligible for protocol duties."""
    return _staking(self).functions.selectableValidators().call()


def active_validators_count(self: "GenLayerClient") -> int:
    """Return the number of validators currently eligible for duties."""
    return _staking(self).functions.selectableValidatorsCount().call()


def joined_validators(self: "GenLayerClient") -> List[ChecksumAddress]:
    """Return every validator wallet in the append-only joined registry."""
    # The joined registry can contain 1,543 entries, so read it in slices. The
    # count is read first so a registry that grows underneath the walk cannot
    # spin forever, and an empty page lets a shrinking walk stop safely.
    staking = _staking(self)
    total = staking.functions.validatorsJoinedCount().call()

    validators: List[ChecksumAddress] = []
    for start in range(0, total, VALIDATORS_JOINED_PAGE_SIZE):
        page = staking.functions.getValidatorsJoined(
            start, VALIDATORS_JOINED_PAGE_SIZE
        ).call()
        if not page:
            break
        validators.extend(page)

    return [v for v in validators if v != ZERO_ADDRESS]


def joined_validators_count(self: "GenLayerClient") -> int:
    """Return the size of the append-only joined validator registry."""
    return _staking(self).functions.validatorsJoinedCount().call()


def is_validator(self: "GenLayerClient", address: AddressLike) -> bool:
    return (
        _staking(self)
        .functions.isValidator(self.w3.to_checksum_address(address))
        .call()
    )


def get_validator_info(self: "GenLayerClient", validator: AddressLike) -> dict:
    """Returns the raw validatorView struct for a validator wallet."""
    return (
        _staking(self)
        .functions.validatorView(self.w3.to_checksum_address(validator))
        .call()
    )


def get_stake_info(
    self: "GenLayerClient", delegator: AddressLike, validator: AddressLike
) -> tuple:
    """Returns (shares, stake) for a delegator on a specific validator."""
    return (
        _staking(self)
        .functions.stakeOf(
            self.w3.to_checksum_address(delegator),
            self.w3.to_checksum_address(validator),
        )
        .call()
    )


def banned_validators(
    self: "GenLayerClient", start_index: int = 0, size: int = 100
) -> List[tuple]:
    """Returns a page of banned validators.

    Each entry is the raw ``(validator, untilEpochBanned, permanentlyBanned)``
    struct returned by ``Staking.getAllBannedValidators``.
    """
    return _staking(self).functions.getAllBannedValidators(start_index, size).call()


def validator_min_stake(self: "GenLayerClient") -> int:
    return _staking(self).functions.validatorMinStake().call()


def delegator_min_stake(self: "GenLayerClient") -> int:
    return _staking(self).functions.delegatorMinStake().call()


# ─── write methods ────────────────────────────────────────────────────


def get_validator_join_context(
    self: "GenLayerClient",
    account: Optional[LocalAccount] = None,
) -> OperatorRegistrationContext:
    """Return the factory-bound context required for a validator join proof."""
    sender = _sender(self, account)
    address_manager_address = _staking(self).functions.addressManager().call()
    address_manager = self.w3.eth.contract(
        address=self.w3.to_checksum_address(address_manager_address),
        abi=ADDRESS_MANAGER_ABI,
    )
    factory = address_manager.functions.getAddressNonZero(
        "ValidatorWalletFactory"
    ).call()
    return OperatorRegistrationContext(
        registrar=self.w3.to_checksum_address(factory),
        owner=self.w3.to_checksum_address(sender.address),
        chain_id=self.w3.eth.chain_id,
    )


def validator_join(
    self: "GenLayerClient",
    amount: int,
    registration: Optional[OperatorRegistrationProof] = None,
    account: Optional[LocalAccount] = None,
    operator: Optional[AddressLike] = None,
) -> HexBytes:
    """Join with a proof-bound operator key and deploy a ValidatorWallet.

    Build ``registration`` with :func:`get_validator_join_context` and
    ``create_operator_registration``. The legacy address-only overloads do not
    exist on the train.
    """
    if operator is not None or not isinstance(registration, OperatorRegistrationProof):
        raise GenLayerError(
            "validator_join now requires an OperatorRegistrationProof; call "
            "get_validator_join_context(), create_operator_registration(), then "
            "pass the resulting registration. An operator address alone is not "
            "accepted by the train contract."
        )

    sender = _sender(self, account)
    context = get_validator_join_context(self, account)
    if not verify_operator_registration(registration, context):
        raise GenLayerError(
            "Operator registration proof does not match the validator wallet "
            "factory, owner, chain, or public key. Build a fresh proof from "
            "get_validator_join_context()."
        )

    contract = _staking(self)
    data = contract.encode_abi(
        "validatorJoin",
        args=[list(registration.operator_pub_key), registration.possession_proof],
    )
    tx = _build(self, sender, _require_staking(self), data, value=amount)
    return _send(self, sender, tx)


def validator_deposit(
    self: "GenLayerClient",
    validator: AddressLike,
    amount: int,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Adds self-stake to an active validator position. Sent through
    the ValidatorWallet so that Staking sees msg.sender == wallet."""
    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi("validatorDeposit", args=[])
    tx = _build(
        self, sender, self.w3.to_checksum_address(validator), data, value=amount
    )
    return _send(self, sender, tx)


def validator_exit(
    self: "GenLayerClient",
    validator: AddressLike,
    shares: int,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Burns `shares` of a validator position. Routed through wallet."""
    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi("validatorExit", args=[shares])
    tx = _build(self, sender, self.w3.to_checksum_address(validator), data)
    return _send(self, sender, tx)


def validator_claim(
    self: "GenLayerClient",
    validator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Claims pending withdrawals on a validator. Staking accepts this
    from any caller (it just pays out to the validator wallet owner)."""
    sender = _sender(self, account)
    contract = _staking(self)
    data = contract.encode_abi(
        "validatorClaim", args=[self.w3.to_checksum_address(validator)]
    )
    tx = _build(self, sender, _require_staking(self), data)
    return _send(self, sender, tx)


def validator_prime(
    self: "GenLayerClient",
    validator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Primes a validator for the next epoch."""
    sender = _sender(self, account)
    contract = _staking(self)
    data = contract.encode_abi(
        "validatorPrime", args=[self.w3.to_checksum_address(validator)]
    )
    tx = _build(self, sender, _require_staking(self), data)
    return _send(self, sender, tx)


def set_operator(
    self: "GenLayerClient",
    validator: AddressLike,
    operator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Explain how to migrate from the removed address-only rotation call."""
    raise GenLayerError(
        "set_operator(address) was removed from the train contract and no "
        "transaction was sent. Build a proof with "
        "get_operator_transfer_context(), call initiate_operator_transfer(), "
        "then complete_operator_transfer() after the transfer delay."
    )


def get_operator_transfer_context(
    self: "GenLayerClient", validator: AddressLike
) -> OperatorRegistrationContext:
    """Context for a rotation proof.

    Rotation is verified by the wallet rather than the factory, so the
    registrar is the wallet's own address. The owner is read from the wallet
    instead of assumed to be the caller: the proof is bound to whatever
    owner() returns, and a mismatch is easier to diagnose here than as an
    onlyOwner revert."""
    wallet = _wallet(self, validator)
    return OperatorRegistrationContext(
        registrar=self.w3.to_checksum_address(validator),
        owner=self.w3.to_checksum_address(wallet.functions.owner().call()),
        chain_id=self.w3.eth.chain_id,
    )


def initiate_operator_transfer(
    self: "GenLayerClient",
    validator: AddressLike,
    registration: OperatorRegistrationProof,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Starts the two-step operator rotation. Owner only.

    `registration` must be built against get_operator_transfer_context — a
    join proof is bound to the factory and will not verify here."""
    context = get_operator_transfer_context(self, validator)
    if not verify_operator_registration(registration, context):
        raise GenLayerError(
            "Operator registration proof does not match the wallet, owner, chain, "
            "or public key. Rotation proofs must use the validator wallet as "
            "their registrar."
        )

    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi(
        "initiateOperatorTransfer",
        args=[list(registration.operator_pub_key), registration.possession_proof],
    )
    tx = _build(self, sender, self.w3.to_checksum_address(validator), data)
    return _send(self, sender, tx)


def complete_operator_transfer(
    self: "GenLayerClient",
    validator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Finalises a pending rotation. Callable by the wallet owner or the
    pending operator, once the factory's operatorTransferDelay has elapsed."""
    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi("completeOperatorTransfer", args=[])
    tx = _build(self, sender, self.w3.to_checksum_address(validator), data)
    return _send(self, sender, tx)


def cancel_operator_transfer(
    self: "GenLayerClient",
    validator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Abandons a pending rotation, leaving the current operator in place."""
    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi("cancelOperatorTransfer", args=[])
    tx = _build(self, sender, self.w3.to_checksum_address(validator), data)
    return _send(self, sender, tx)


def get_pending_operator(self: "GenLayerClient", validator: AddressLike) -> dict:
    """Pending operator and when its transfer was initiated (0 when none)."""
    wallet = _wallet(self, validator)
    operator, initiated_at = wallet.functions.getPendingOperator().call()
    return {
        "operator": self.w3.to_checksum_address(operator),
        "initiated_at": int(initiated_at),
    }


def set_identity(
    self: "GenLayerClient",
    validator: AddressLike,
    moniker: str,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Sets the public moniker for a validator wallet."""
    sender = _sender(self, account)
    wallet = _wallet(self, validator)
    data = wallet.encode_abi("setIdentity", args=[moniker])
    tx = _build(self, sender, self.w3.to_checksum_address(validator), data)
    return _send(self, sender, tx)


def delegator_join(
    self: "GenLayerClient",
    validator: AddressLike,
    amount: int,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Delegates `amount` GEN to a validator."""
    sender = _sender(self, account)
    contract = _staking(self)
    data = contract.encode_abi(
        "delegatorJoin", args=[self.w3.to_checksum_address(validator)]
    )
    tx = _build(self, sender, _require_staking(self), data, value=amount)
    return _send(self, sender, tx)


def delegator_exit(
    self: "GenLayerClient",
    validator: AddressLike,
    shares: int,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Burns `shares` of a delegator position on a specific validator."""
    sender = _sender(self, account)
    contract = _staking(self)
    data = contract.encode_abi(
        "delegatorExit", args=[self.w3.to_checksum_address(validator), shares]
    )
    tx = _build(self, sender, _require_staking(self), data)
    return _send(self, sender, tx)


def delegator_claim(
    self: "GenLayerClient",
    validator: AddressLike,
    account: Optional[LocalAccount] = None,
) -> HexBytes:
    """Claims pending delegator withdrawals from a validator."""
    sender = _sender(self, account)
    contract = _staking(self)
    data = contract.encode_abi(
        "delegatorClaim", args=[self.w3.to_checksum_address(validator)]
    )
    tx = _build(self, sender, _require_staking(self), data)
    return _send(self, sender, tx)
