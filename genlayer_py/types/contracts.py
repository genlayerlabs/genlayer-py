from typing import Any, TypedDict


class ContractMethodBase(TypedDict):
    params: list[Any]
    kwparams: dict[str, Any]


class ContractMethod(ContractMethodBase):
    ret: Any
    readonly: bool


class ContractSchema(TypedDict):
    ctor: ContractMethodBase
    methods: dict[str, ContractMethod]


class SimValidatorConfig(TypedDict):
    stake: int
    provider: str
    model: str
    config: dict[str, Any]
    plugin: str
    plugin_config: dict[str, Any]


class SimConfig(TypedDict, total=False):
    validators: list[SimValidatorConfig]
    genvm_datetime: str  # ISO format datetime string

    # Deprecated values - don't use these, we'll remove them in a future version
    provider: str
    model: str
    config: dict[str, Any]
    plugin: str
    plugin_config: dict[str, Any]
