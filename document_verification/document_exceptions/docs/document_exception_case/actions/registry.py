"""Action registry seed for document_exception_case."""

from __future__ import annotations


DOC_ID = "document_exception_case"
ALLOWED_ACTIONS = ['create', 'assign', 'review', 'remediate', 'reject', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': None}, 'assign': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': 'in_review'}, 'review': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': 'in_review'}, 'remediate': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': None}, 'reject': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': 'rejected'}, 'close': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['opened', 'in_review', 'remediated', 'rejected'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
