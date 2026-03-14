"""Doc runtime hooks for verification_result."""

class DocRuntime:
    doc_key = "verification_result"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
