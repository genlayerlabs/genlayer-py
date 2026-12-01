import importlib
import pkgutil
from copy import deepcopy

import pytest

import genlayer_py
from genlayer_py import chains
from genlayer_py.config.transactions import TransactionConfig
from genlayer_py.types import GenLayerRawTransaction, NativeCurrency

_MODULES_WITH_ALL = [
    "genlayer_py",
    "genlayer_py.assertions",
    "genlayer_py.exceptions",
    *sorted(
        name
        for _, name, is_pkg in pkgutil.walk_packages(
            genlayer_py.__path__, genlayer_py.__name__ + "."
        )
        if is_pkg and hasattr(importlib.import_module(name), "__all__")
    ),
]


@pytest.mark.parametrize("module_name", _MODULES_WITH_ALL)
def test_all_names_resolve(module_name):
    module = importlib.import_module(module_name)
    assert len(module.__all__) == len(set(module.__all__))
    for name in module.__all__:
        assert hasattr(module, name), name


def _star_namespace() -> dict:
    namespace: dict = {}
    exec("from genlayer_py import *", namespace)
    return namespace


def test_star_import_re_exports_chains():
    namespace = _star_namespace()
    for name in chains.__all__:
        assert namespace[name] is getattr(chains, name)


def test_star_import_does_not_shadow_stdlib_modules():
    namespace = _star_namespace()
    assert "logging" not in namespace
    assert "types" not in namespace


@pytest.mark.parametrize(
    "instance",
    [
        NativeCurrency(name="GEN", symbol="GEN", decimals=18),
        TransactionConfig(wait_interval=1, retries=1),
    ],
    ids=lambda x: type(x).__name__,
)
def test_dataclasses_are_slotted(instance):
    assert not hasattr(instance, "__dict__")
    with pytest.raises(AttributeError):
        instance.not_a_field = 1
    assert deepcopy(instance) == instance


def test_chain_keeps_dict_for_runtime_markers():
    chain = deepcopy(chains.localnet)
    setattr(chain, "__consensus_abi_fetched_from_rpc", True)
    assert getattr(chain, "__consensus_abi_fetched_from_rpc") is True


def test_raw_transaction_nested_dataclasses_are_slotted():
    assert "__slots__" in vars(GenLayerRawTransaction)
    assert "__slots__" in vars(GenLayerRawTransaction.LastRound)
    assert "__slots__" in vars(GenLayerRawTransaction.ReadStateBlockRange)
