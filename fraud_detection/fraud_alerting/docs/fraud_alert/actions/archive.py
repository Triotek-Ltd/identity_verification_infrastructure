"""Action handler seed for fraud_alert:archive."""

from __future__ import annotations


DOC_ID = "fraud_alert"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['raised', 'triaged', 'in_review', 'confirmed', 'dismissed'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['fraud_rule', 'fraud_review_case', 'watchlist_match', 'identity_check_case'], 'borrowed_fields': ['source context from verification/results or payment events'], 'inferred_roles': ['finance officer', 'case owner']}, 'actors': ['finance officer', 'case owner'], 'action_actors': {'create': ['finance officer'], 'close': ['case owner'], 'archive': ['case owner']}}

def handle_archive(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = ACTION_RULE.get("transitions_to")
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
