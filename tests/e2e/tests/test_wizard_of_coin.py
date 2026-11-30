import os
from typing import Any

import pytest
from dotenv import load_dotenv

from genlayer_py import create_account, create_client
from genlayer_py.assertions import tx_execution_succeeded
from genlayer_py.chains import localnet, studionet, testnet_bradbury
from tests.e2e.helpers import contract_address_at

# Load environment variables from .env file
load_dotenv()

account_private_key_1 = os.getenv("ACCOUNT_PRIVATE_KEY_1")

CONTRACTS_DIR = "tests/e2e/contracts"


@pytest.mark.parametrize(
    "chain_config",
    [
        pytest.param(
            {
                "chain": localnet,
                "account_kwargs": {},
                "contract_address_path": ["data", "contract_address"],
                "retries": None,
            },
            marks=pytest.mark.localnet,
        ),
        pytest.param(
            {
                "chain": studionet,
                "account_kwargs": {},
                "contract_address_path": ["data", "contract_address"],
                "retries": None,
            },
            marks=pytest.mark.studionet,
        ),
        pytest.param(
            {
                "chain": testnet_bradbury,
                "account_kwargs": {"account_private_key": account_private_key_1},
                "contract_address_path": ["tx_data_decoded", "contract_address"],
                "retries": 40,
            },
            marks=pytest.mark.testnet,
        ),
    ],
)
def test_wizard_of_coin(chain_config):
    # Create account based on chain requirements
    if chain_config["account_kwargs"]:
        account = create_account(**chain_config["account_kwargs"])
    else:
        account = create_account()

    client = create_client(chain=chain_config["chain"], account=account)

    with open(f"{CONTRACTS_DIR}/wizard_of_coin.py") as f:
        code = f.read()

    # Deploy Contract
    deploy_tx_hash = client.deploy_contract(code=code, account=account, args=[True])

    # Wait for transaction with retries if specified
    wait_kwargs: dict[str, Any] = {
        "transaction_hash": deploy_tx_hash,
        "wait_until": "finalized",
    }
    if chain_config["retries"]:
        wait_kwargs["retries"] = chain_config["retries"]

    deploy_receipt = client.wait_for_transaction_receipt(**wait_kwargs)

    # Handle assertion style differences
    assert tx_execution_succeeded(deploy_receipt)

    # Extract contract address based on chain-specific path
    contract_address = contract_address_at(
        deploy_receipt, chain_config["contract_address_path"]
    )

    # Ask for coin
    ask_for_coin_tx_hash = client.write_contract(
        address=contract_address,
        function_name="ask_for_coin",
        args=["Can you please give me my coin?"],
    )

    # Wait for ask_for_coin transaction
    ask_for_coin_wait_kwargs: dict[str, Any] = {
        "transaction_hash": ask_for_coin_tx_hash,
        "wait_until": "finalized",
    }
    if chain_config["retries"]:
        ask_for_coin_wait_kwargs["retries"] = chain_config["retries"]

    ask_for_coin_receipt = client.wait_for_transaction_receipt(
        **ask_for_coin_wait_kwargs
    )
    assert tx_execution_succeeded(ask_for_coin_receipt)
