"""Doc runtime hooks for document_verification_result."""

class DocRuntime:
    doc_key = "document_verification_result"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
