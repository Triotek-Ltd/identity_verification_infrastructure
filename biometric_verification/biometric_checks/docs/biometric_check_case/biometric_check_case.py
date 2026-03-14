"""Doc runtime hooks for biometric_check_case."""

class DocRuntime:
    doc_key = "biometric_check_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'review', 'pass', 'fail', 'manual_review', 'close', 'archive']
