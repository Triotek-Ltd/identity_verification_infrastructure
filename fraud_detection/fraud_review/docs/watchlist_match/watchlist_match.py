"""Doc runtime hooks for watchlist_match."""

class DocRuntime:
    doc_key = "watchlist_match"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'clear', 'escalate', 'archive']
