from typing import Any, Literal

from eth_account.signers.local import LocalAccount
from eth_typing import Address, ChecksumAddress, HexStr
from hexbytes import HexBytes
from web3 import Web3
from web3.eth import Eth
from web3.types import ENS, BlockIdentifier, Nonce, _Hash32

from genlayer_py.accounts.actions import fund_account, get_current_nonce
from genlayer_py.chains.actions import initialize_consensus_smart_contract
from genlayer_py.config import transaction_config
from genlayer_py.contracts.actions import (
    appeal_transaction,
    can_appeal,
    deploy_contract,
    estimate_fees_distribution,
    estimate_transaction_fees,
    estimate_transaction_fees_for_write,
    estimate_transaction_fees_from_simulation,
    get_appeal_charge,
    get_appeal_quote,
    get_contract_schema,
    get_contract_schema_for_code,
    get_current_fee_policy,
    get_last_round_data,
    get_min_appeal_bond,
    get_round_data,
    get_round_number,
    read_contract,
    simulate_write_contract,
    top_up_and_submit_appeal,
    top_up_fees,
    write_contract,
)
from genlayer_py.provider import GenLayerProvider
from genlayer_py.staking.actions import (
    AddressLike,
    active_validators,
    active_validators_count,
    banned_validators,
    cancel_operator_transfer,
    complete_operator_transfer,
    delegator_claim,
    delegator_exit,
    delegator_join,
    delegator_min_stake,
    get_operator_transfer_context,
    get_pending_operator,
    get_stake_info,
    get_validator_info,
    get_validator_join_context,
    initiate_operator_transfer,
    is_validator,
    joined_validators,
    joined_validators_count,
    set_identity,
    set_operator,
    validator_claim,
    validator_deposit,
    validator_exit,
    validator_join,
    validator_min_stake,
    validator_prime,
)
from genlayer_py.staking.actions import (
    epoch as staking_epoch,
)
from genlayer_py.staking.operator_registration import (
    OperatorRegistrationContext,
    OperatorRegistrationProof,
)
from genlayer_py.transactions.actions import (
    debug_trace_transaction,
    get_transaction,
    get_transaction_lifecycle,
    get_triggered_transaction_ids,
    wait_for_decision,
    wait_for_finalization,
    wait_for_transaction_receipt,
)
from genlayer_py.transactions.fees import (
    FeeEstimateOptions,
    FeePolicyQuote,
    FeesDistribution,
    FeesDistributionInput,
    SimulationFeeEstimateOptions,
    TransactionFeeEstimate,
    TransactionFeeOptions,
)
from genlayer_py.types import (
    CalldataEncodable,
    ContractSchema,
    GenLayerChain,
    GenLayerTransaction,
    SimConfig,
    TransactionHashVariant,
)
from genlayer_py.types.transactions import ProtocolTransactionLifecycle


class GenLayerClient(Eth):
    """Client for interacting with the GenLayer network.

    Provides methods for deploying and calling intelligent contracts,
    managing transactions, and staking operations.
    """

    def __init__(
        self, chain_config: GenLayerChain, account: LocalAccount | None = None
    ) -> None:
        self.chain = chain_config
        self.local_account = account
        url = chain_config.rpc_urls["default"]["http"][0]
        self.provider = GenLayerProvider(url)
        web3 = Web3(provider=self.provider)

        super().__init__(web3)

    ## Account actions
    def fund_account(
        self, address: Address | ChecksumAddress | ENS, amount: int
    ) -> HexBytes:
        """Funds an account with test tokens. Localnet only."""
        return fund_account(self, address, amount)

    def get_current_nonce(
        self,
        address: Address | ChecksumAddress | ENS | None = None,
        block_identifier: BlockIdentifier | None = None,
    ) -> Nonce:
        """Returns the current nonce (transaction count) for an account."""
        return get_current_nonce(self, address, block_identifier)

    # Chain actions
    def initialize_consensus_smart_contract(
        self,
        force_reset: bool = False,
    ) -> None:
        """Initializes the consensus contract configuration from the network."""
        return initialize_consensus_smart_contract(self=self, force_reset=force_reset)

    # Contract actions
    def read_contract(
        self,
        address: Address | ChecksumAddress,
        function_name: str,
        args: list[CalldataEncodable] | None = None,
        kwargs: dict[str, CalldataEncodable] | None = None,
        account: LocalAccount | None = None,
        raw_return: bool = False,
        transaction_hash_variant: TransactionHashVariant = TransactionHashVariant.LATEST_NONFINAL,
        sim_config: SimConfig | None = None,
    ) -> CalldataEncodable:
        """Executes a read-only contract call without modifying state."""
        return read_contract(
            self=self,
            address=address,
            function_name=function_name,
            args=args,
            kwargs=kwargs,
            account=account,
            raw_return=raw_return,
            transaction_hash_variant=transaction_hash_variant,
            sim_config=sim_config,
        )

    def write_contract(
        self,
        address: Address | ChecksumAddress,
        function_name: str,
        account: LocalAccount | None = None,
        consensus_max_rotations: int | None = None,
        value: int = 0,
        leader_only: bool = False,
        args: list[CalldataEncodable] | None = None,
        kwargs: dict[str, CalldataEncodable] | None = None,
        sim_config: SimConfig | None = None,
        valid_until: int | None = None,
        fees: TransactionFeeOptions | None = None,
    ) -> HexStr:
        """Executes a state-modifying function on a contract through consensus.

        ``value`` is in wei; the resolved ``fees`` fee value is sent on top of it.
        Returns the GenLayer transaction id, not the EVM transaction hash.
        """
        return write_contract(
            self=self,
            address=address,
            function_name=function_name,
            account=account,
            consensus_max_rotations=consensus_max_rotations,
            value=value,
            leader_only=leader_only,
            args=args,
            kwargs=kwargs,
            sim_config=sim_config,
            valid_until=valid_until,
            fees=fees,
        )

    def simulate_write_contract(
        self,
        address: Address | ChecksumAddress,
        function_name: str,
        account: LocalAccount | None = None,
        args: list[CalldataEncodable] | None = None,
        kwargs: dict[str, CalldataEncodable] | None = None,
        value: int = 0,
        leader_only: bool = False,
        fees: TransactionFeeOptions | None = None,
        sim_config: SimConfig | None = None,
        transaction_hash_variant: TransactionHashVariant = TransactionHashVariant.LATEST_NONFINAL,
    ) -> dict[str, Any]:
        """Simulates a state-modifying contract call without executing on-chain. Localnet only."""
        return simulate_write_contract(
            self=self,
            address=address,
            function_name=function_name,
            args=args,
            kwargs=kwargs,
            account=account,
            value=value,
            leader_only=leader_only,
            fees=fees,
            sim_config=sim_config,
            transaction_hash_variant=transaction_hash_variant,
        )

    def deploy_contract(
        self,
        code: str | bytes,
        account: LocalAccount | None = None,
        args: list[CalldataEncodable] | None = None,
        kwargs: dict[str, CalldataEncodable] | None = None,
        consensus_max_rotations: int | None = None,
        leader_only: bool = False,
        sim_config: SimConfig | None = None,
        valid_until: int | None = None,
        fees: TransactionFeeOptions | None = None,
    ) -> HexStr:
        """Deploys a new intelligent contract to GenLayer.

        Returns the GenLayer transaction id, not the EVM transaction hash.
        """
        return deploy_contract(
            self=self,
            code=code,
            account=account,
            args=args,
            kwargs=kwargs,
            consensus_max_rotations=consensus_max_rotations,
            leader_only=leader_only,
            sim_config=sim_config,
            valid_until=valid_until,
            fees=fees,
        )

    def get_contract_schema(
        self,
        address: Address | ChecksumAddress,
    ) -> ContractSchema:
        """Gets the schema (methods and constructor) of a deployed contract. Localnet only."""
        return get_contract_schema(
            self=self,
            address=address,
        )

    def get_contract_schema_for_code(
        self,
        contract_code: str | bytes,
    ) -> ContractSchema:
        """Generates a schema for contract code without deploying it. Localnet only."""
        return get_contract_schema_for_code(
            self=self,
            contract_code=contract_code,
        )

    def get_current_fee_policy(self) -> FeePolicyQuote:
        """Returns the active fee price policy used to build user-side caps."""
        return get_current_fee_policy(self=self)

    def estimate_fees_distribution(
        self,
        options: FeeEstimateOptions | None = None,
    ) -> FeesDistribution:
        """Builds a fee distribution with caps derived from the active fee policy."""
        return estimate_fees_distribution(self=self, options=options)

    def estimate_transaction_fees(
        self,
        options: FeeEstimateOptions | None = None,
    ) -> TransactionFeeEstimate:
        """Builds a complete transaction fees object, including feeValue."""
        return estimate_transaction_fees(self=self, options=options)

    def estimate_transaction_fees_from_simulation(
        self,
        options: SimulationFeeEstimateOptions,
    ) -> TransactionFeeEstimate:
        """Builds a complete transaction fees object from a representative simulation."""
        return estimate_transaction_fees_from_simulation(self=self, options=options)

    def estimate_transaction_fees_for_write(
        self,
        address: Address | ChecksumAddress,
        function_name: str,
        account: LocalAccount | None = None,
        args: list[CalldataEncodable] | None = None,
        kwargs: dict[str, CalldataEncodable] | None = None,
        value: int = 0,
        leader_only: bool = False,
        options: FeeEstimateOptions | None = None,
        sim_config: SimConfig | None = None,
        transaction_hash_variant: TransactionHashVariant = TransactionHashVariant.LATEST_NONFINAL,
    ) -> TransactionFeeEstimate:
        """Builds a complete transaction fees object for a concrete write call."""
        return estimate_transaction_fees_for_write(
            self=self,
            address=address,
            function_name=function_name,
            account=account,
            args=args,
            kwargs=kwargs,
            value=value,
            leader_only=leader_only,
            options=options,
            sim_config=sim_config,
            transaction_hash_variant=transaction_hash_variant,
        )

    def top_up_fees(
        self,
        transaction_id: HexStr,
        distribution: FeesDistributionInput,
        value: int,
        account: LocalAccount | None = None,
    ) -> HexStr:
        """Deposits additional fee budget for an existing consensus transaction.

        ``value`` is in wei. Returns the EVM transaction hash.
        """
        return top_up_fees(
            self=self,
            transaction_id=transaction_id,
            distribution=distribution,
            account=account,
            value=value,
        )

    def top_up_and_submit_appeal(
        self,
        transaction_id: HexStr,
        distribution: FeesDistributionInput,
        account: LocalAccount | None = None,
        value: int | None = None,
        expected_decision_id: int | None = None,
    ) -> HexStr:
        """Deposits appeal funding and submits an appeal.

        Omitted decision/value inputs are resolved from the authoritative
        appeal quote on both Studio and deployed Consensus.
        """
        return top_up_and_submit_appeal(
            self=self,
            transaction_id=transaction_id,
            distribution=distribution,
            account=account,
            value=value,
            expected_decision_id=expected_decision_id,
        )

    # Transaction actions
    # Shadows Eth.wait_for_transaction_receipt with GenLayer consensus polling
    def wait_for_transaction_receipt(  # pyright: ignore[reportIncompatibleMethodOverride]
        self,
        transaction_hash: _Hash32,
        wait_until: Literal["decided", "finalized"] = "decided",
        interval: int = transaction_config.wait_interval,
        retries: int = transaction_config.retries,
        full_transaction: bool = False,
    ) -> GenLayerTransaction:
        """Poll for a stored decision (default) or stored finalization.

        Polls every ``interval`` ms at most ``retries`` times, then raises
        ``GenLayerError``; also raises it if the transaction is missing, or is
        canceled while waiting for ``finalized``. The result is simplified
        unless ``full_transaction``.
        """
        return wait_for_transaction_receipt(
            self=self,
            transaction_hash=transaction_hash,
            wait_until=wait_until,
            interval=interval,
            retries=retries,
            full_transaction=full_transaction,
        )

    def wait_for_decision(
        self,
        transaction_hash: _Hash32,
        interval: int = transaction_config.wait_interval,
        retries: int = transaction_config.retries,
        full_transaction: bool = False,
    ) -> GenLayerTransaction:
        """Poll until the stored transaction state is decided or terminal.

        Polling and the return value are as in ``wait_for_transaction_receipt``.
        """
        return wait_for_decision(
            self=self,
            transaction_hash=transaction_hash,
            interval=interval,
            retries=retries,
            full_transaction=full_transaction,
        )

    def wait_for_finalization(
        self,
        transaction_hash: _Hash32,
        interval: int = transaction_config.wait_interval,
        retries: int = transaction_config.retries,
        full_transaction: bool = False,
    ) -> GenLayerTransaction:
        """Poll until the stored transaction state is finalized.

        Polling and the return value are as in ``wait_for_transaction_receipt``;
        also raises ``GenLayerError`` if the transaction is canceled.
        """
        return wait_for_finalization(
            self=self,
            transaction_hash=transaction_hash,
            interval=interval,
            retries=retries,
            full_transaction=full_transaction,
        )

    # Shadows Eth.get_transaction with the decoded GenLayer transaction
    def get_transaction(  # pyright: ignore[reportIncompatibleMethodOverride]
        self,
        transaction_hash: _Hash32,
    ) -> GenLayerTransaction:
        """Fetch transaction data with a stable stored-state ``lifecycle``.

        The lifecycle's ``state`` is one of processing, decided, finalized, or
        canceled. Processing carries ``phase`` and decided carries ``outcome``.
        The train exposes ``tx_execution_hash``; legacy receipt bytes are
        unavailable, so ``tx_receipt`` is ``None``.
        """
        return get_transaction(self=self, transaction_hash=transaction_hash)

    def get_transaction_lifecycle(
        self,
        transaction_hash: _Hash32,
        timestamp: int | None = None,
    ) -> ProtocolTransactionLifecycle:
        """Return advanced stored/projected/action protocol lifecycle data.

        If current Studio does not expose the advanced RPC, only its provable
        stored status is returned: projection repeats it, resolution is
        NoOp/Unspecified, and decision identity is inactive.
        """
        return get_transaction_lifecycle(
            self=self,
            transaction_hash=transaction_hash,
            timestamp=timestamp,
        )

    def get_triggered_transaction_ids(
        self,
        transaction_hash: _Hash32,
    ) -> list[HexStr]:
        """Returns transaction IDs of child transactions created from emitted messages."""
        return get_triggered_transaction_ids(
            self=self, transaction_hash=transaction_hash
        )

    def debug_trace_transaction(
        self,
        transaction_hash: _Hash32,
        round: int = 0,
    ) -> dict[str, Any]:
        """Fetches the full execution trace including return data, stdout, stderr, and GenVM logs."""
        return debug_trace_transaction(
            self=self, transaction_hash=transaction_hash, round=round
        )

    def appeal_transaction(
        self,
        transaction_id: HexStr,
        account: LocalAccount | None = None,
        value: int | None = None,
        expected_decision_id: int | None = None,
    ) -> HexStr:
        """Appeals a consensus transaction to trigger a new round of validation.
        Returns the original transaction_id (appeals operate on the same tx).
        Missing decision/value inputs are filled from the authoritative quote
        on both Studio and deployed Consensus.
        """
        return appeal_transaction(
            self=self,
            transaction_id=transaction_id,
            account=account,
            value=value,
            expected_decision_id=expected_decision_id,
        )

    def get_round_number(self, transaction_id: HexStr) -> int:
        """Returns the current consensus round number for a transaction."""
        return get_round_number(self=self, transaction_id=transaction_id)

    def get_round_data(self, transaction_id: HexStr, round: int) -> tuple[Any, ...]:
        """Returns detailed data for a specific consensus round."""
        return get_round_data(self=self, transaction_id=transaction_id, round=round)

    def get_last_round_data(self, transaction_id: HexStr) -> list[Any]:
        """Returns the current round number and its data."""
        return get_last_round_data(self=self, transaction_id=transaction_id)

    def can_appeal(
        self,
        transaction_id: HexStr,
        expected_decision_id: int | None = None,
    ) -> bool:
        """Checks whether the exact active decision can be appealed."""
        return can_appeal(
            self=self,
            transaction_id=transaction_id,
            expected_decision_id=expected_decision_id,
        )

    def get_appeal_quote(self, transaction_id: HexStr) -> dict[str, int]:
        """Returns the latest decision id, appeal charges, and deadline."""
        return get_appeal_quote(self=self, transaction_id=transaction_id)

    def get_appeal_charge(self, transaction_id: HexStr) -> int:
        """Returns the full appeal payment (bond plus induced-work funding)."""
        return get_appeal_charge(self=self, transaction_id=transaction_id)

    def get_min_appeal_bond(self, transaction_id: HexStr) -> int:
        """Deprecated alias for :meth:`get_appeal_charge`."""
        return get_min_appeal_bond(self=self, transaction_id=transaction_id)

    # ── Staking actions (EVM, not consensus-layer) ────────────────────
    # Mirrors genlayer-js StakingActions. Requires chain.staking_contract
    # to be set — see examples/staking.py or the bradbury chain preset.

    def staking_epoch(self) -> int:
        """Returns the current staking epoch."""
        return staking_epoch(self=self)

    def active_validators(self) -> list[ChecksumAddress]:
        """Returns ValidatorWallet addresses currently eligible for duties."""
        return active_validators(self=self)

    def active_validators_count(self) -> int:
        """Returns the number of validators currently eligible for duties."""
        return active_validators_count(self=self)

    def joined_validators(self) -> list[ChecksumAddress]:
        """Returns every ValidatorWallet in the append-only joined registry."""
        return joined_validators(self=self)

    def joined_validators_count(self) -> int:
        """Returns the size of the append-only joined validator registry."""
        return joined_validators_count(self=self)

    def is_validator(self, address: AddressLike) -> bool:
        return is_validator(self=self, address=address)

    def get_validator_info(self, validator: AddressLike) -> tuple[Any, ...]:
        """Returns the raw validatorView struct for a validator wallet."""
        return get_validator_info(self=self, validator=validator)

    def get_stake_info(self, delegator: AddressLike, validator: AddressLike) -> int:
        """Returns a delegator's stake position on a validator."""
        return get_stake_info(self=self, delegator=delegator, validator=validator)

    def banned_validators(
        self, start_index: int = 0, size: int = 100
    ) -> list[ChecksumAddress]:
        return banned_validators(self=self, start_index=start_index, size=size)

    def validator_min_stake(self) -> int:
        return validator_min_stake(self=self)

    def delegator_min_stake(self) -> int:
        return delegator_min_stake(self=self)

    def validator_join(
        self,
        amount: int,
        registration: OperatorRegistrationProof | None = None,
        account: LocalAccount | None = None,
        operator: AddressLike | None = None,
    ) -> HexBytes:
        """Joins with a proof-bound operator key and deploys a ValidatorWallet."""
        return validator_join(
            self=self,
            amount=amount,
            registration=registration,
            account=account,
            operator=operator,
        )

    def get_validator_join_context(
        self, account: LocalAccount | None = None
    ) -> OperatorRegistrationContext:
        """Factory-bound context for building a validator join proof."""
        return get_validator_join_context(self=self, account=account)

    def validator_deposit(
        self, validator: AddressLike, amount: int, account: LocalAccount | None = None
    ) -> HexBytes:
        """Adds stake to an active validator. Routed via the wallet so
        Staking sees msg.sender == wallet (required by the contract)."""
        return validator_deposit(
            self=self, validator=validator, amount=amount, account=account
        )

    def validator_exit(
        self, validator: AddressLike, shares: int, account: LocalAccount | None = None
    ) -> HexBytes:
        """Burns validator shares. Routed via the wallet."""
        return validator_exit(
            self=self, validator=validator, shares=shares, account=account
        )

    def validator_claim(
        self, validator: AddressLike, account: LocalAccount | None = None
    ) -> HexBytes:
        return validator_claim(self=self, validator=validator, account=account)

    def validator_prime(
        self, validator: AddressLike, account: LocalAccount | None = None
    ) -> HexBytes:
        return validator_prime(self=self, validator=validator, account=account)

    def set_operator(
        self,
        validator: AddressLike,
        operator: AddressLike,
        account: LocalAccount | None = None,
    ) -> HexBytes:
        """Raises with migration guidance for proof-based operator rotation."""
        return set_operator(
            self=self, validator=validator, operator=operator, account=account
        )

    def get_operator_transfer_context(
        self, validator: AddressLike
    ) -> OperatorRegistrationContext:
        """Wallet-bound context for building a rotation proof."""
        return get_operator_transfer_context(self=self, validator=validator)

    def initiate_operator_transfer(
        self,
        validator: AddressLike,
        registration: OperatorRegistrationProof,
        account: LocalAccount | None = None,
    ) -> HexBytes:
        """Starts the two-step operator rotation (CON-715)."""
        return initiate_operator_transfer(
            self=self, validator=validator, registration=registration, account=account
        )

    def complete_operator_transfer(
        self, validator: AddressLike, account: LocalAccount | None = None
    ) -> HexBytes:
        """Finalises a pending operator rotation."""
        return complete_operator_transfer(
            self=self, validator=validator, account=account
        )

    def cancel_operator_transfer(
        self, validator: AddressLike, account: LocalAccount | None = None
    ) -> HexBytes:
        """Abandons a pending operator rotation."""
        return cancel_operator_transfer(self=self, validator=validator, account=account)

    def get_pending_operator(self, validator: AddressLike) -> dict[str, Any]:
        """Pending operator and when its transfer was initiated."""
        return get_pending_operator(self=self, validator=validator)

    def set_identity(
        self, validator: AddressLike, moniker: str, account: LocalAccount | None = None
    ) -> HexBytes:
        return set_identity(
            self=self, validator=validator, moniker=moniker, account=account
        )

    def delegator_join(
        self, validator: AddressLike, amount: int, account: LocalAccount | None = None
    ) -> HexBytes:
        return delegator_join(
            self=self, validator=validator, amount=amount, account=account
        )

    def delegator_exit(
        self, validator: AddressLike, shares: int, account: LocalAccount | None = None
    ) -> HexBytes:
        return delegator_exit(
            self=self, validator=validator, shares=shares, account=account
        )

    def delegator_claim(
        self, validator: AddressLike, account: LocalAccount | None = None
    ) -> HexBytes:
        return delegator_claim(self=self, validator=validator, account=account)
