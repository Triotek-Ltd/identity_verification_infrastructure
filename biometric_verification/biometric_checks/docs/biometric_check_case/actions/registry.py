"""Action registry seed for biometric_check_case."""

from __future__ import annotations


DOC_ID = "biometric_check_case"
ALLOWED_ACTIONS = ['create', 'submit', 'review', 'pass', 'fail', 'manual_review', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'review': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'pass': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'fail': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'manual_review': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}, 'close': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': 'archived'}}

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
