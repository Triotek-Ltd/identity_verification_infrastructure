"""Doc runtime hooks for biometric_match_result."""

class DocRuntime:
    doc_key = "biometric_match_result"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
