"""Doc runtime hooks for verified_identity_profile."""

class DocRuntime:
    doc_key = "verified_identity_profile"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'refresh', 'revoke', 'archive']
