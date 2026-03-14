"""Doc runtime hooks for fraud_review_case."""

class DocRuntime:
    doc_key = "fraud_review_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'investigate', 'confirm', 'dismiss', 'close', 'archive']
