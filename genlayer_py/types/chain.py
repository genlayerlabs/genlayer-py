from dataclasses import dataclass
from typing import Any, TypedDict


@dataclass(slots=True)
class NativeCurrency:
    name: str
    symbol: str
    decimals: int


@dataclass(slots=True)
class Chain:
    id: int
    name: str
    rpc_urls: dict
    native_currency: NativeCurrency
    block_explorers: dict
    testnet: bool


class ContractInfo(TypedDict):
    address: str
    abi: list[Any]
    bytecode: str


class SimpleContractInfo(TypedDict):
    address: str
    abi: list[Any]


@dataclass(slots=True)
class GenLayerChain(Chain):
    consensus_main_contract: ContractInfo | None
    consensus_data_contract: ContractInfo | None
    fee_manager_contract: SimpleContractInfo | None
    rounds_storage_contract: SimpleContractInfo | None
    appeals_contract: SimpleContractInfo | None
    staking_contract: SimpleContractInfo | None
    default_number_of_initial_validators: int
    default_consensus_max_rotations: int
    is_studio: bool = False
    # Second RPC for eth_sendRawTransaction when the default RPC does not serve it,
    # as on the GenLayer node RPCs of the public testnets
    broadcast_fallback_rpc_url: str | None = None
