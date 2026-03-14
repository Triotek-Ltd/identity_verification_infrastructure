"""Doc runtime hooks for document_exception_case."""

class DocRuntime:
    doc_key = "document_exception_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'review', 'remediate', 'reject', 'close', 'archive']
