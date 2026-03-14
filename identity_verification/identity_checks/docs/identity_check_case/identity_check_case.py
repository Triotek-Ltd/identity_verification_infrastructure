"""Doc runtime hooks for identity_check_case."""

class DocRuntime:
    doc_key = "identity_check_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'review', 'pass', 'fail', 'manual_review', 'close', 'archive']
