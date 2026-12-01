from __future__ import annotations

from typing import TYPE_CHECKING

from .fees import (
    CALL_KEY_DEPLOY,
    CALL_KEY_UNNAMED,
    CALL_KEY_WILDCARD,
    DEFAULT_FEES_DISTRIBUTION,
    DEPLOY_CALL_KEY,
    MESSAGE_ALLOCATION_ROOT_PARENT_INDEX,
    MessageType,
    build_estimated_fees_distribution,
    calculate_local_round_fees,
    create_fees_distribution,
    create_top_up_fees_distribution,
    deploy_call_key,
    derive_external_message_call_key,
    derive_internal_message_call_key,
    encode_external_message_fee_params,
    encode_internal_message_fee_params,
    extract_studio_fee_policy,
)

if TYPE_CHECKING:
    from genlayer_py.types import GenLayerTransaction


def is_successful(transaction: GenLayerTransaction) -> bool:
    """Accepted, or finalized without a failed outcome, and executed to a return."""
    from .actions import is_successful as _is_successful

    return _is_successful(transaction)


__all__ = [
    "CALL_KEY_DEPLOY",
    "CALL_KEY_UNNAMED",
    "CALL_KEY_WILDCARD",
    "DEFAULT_FEES_DISTRIBUTION",
    "DEPLOY_CALL_KEY",
    "MESSAGE_ALLOCATION_ROOT_PARENT_INDEX",
    "MessageType",
    "build_estimated_fees_distribution",
    "calculate_local_round_fees",
    "create_fees_distribution",
    "create_top_up_fees_distribution",
    "deploy_call_key",
    "derive_external_message_call_key",
    "derive_internal_message_call_key",
    "encode_external_message_fee_params",
    "encode_internal_message_fee_params",
    "extract_studio_fee_policy",
    "is_successful",
]
