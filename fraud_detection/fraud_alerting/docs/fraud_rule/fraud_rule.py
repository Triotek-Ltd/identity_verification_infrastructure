"""Doc runtime hooks for fraud_rule."""

class DocRuntime:
    doc_key = "fraud_rule"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'activate', 'retire', 'archive']
