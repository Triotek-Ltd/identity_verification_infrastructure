"""Doc runtime hooks for fraud_alert."""

class DocRuntime:
    doc_key = "fraud_alert"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'triage', 'link_case', 'dismiss', 'close', 'archive']
