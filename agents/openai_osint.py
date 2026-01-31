import json
from datetime import datetime, timezone

from osint_red_team_agent.agents.base import BaseAgent


class OpenAIOSINTAgent(BaseAgent):
    def __init__(self, name, domain, guardrails, execution_mode):
        super().__init__(
            name=name,
            domain=domain,
            guardrails=guardrails,
            execution_mode=execution_mode,
        )

    def run(self, target):
        # Scope enforcement
        if not self.guardrails.is_domain_allowed(self.domain):
            return []

        # Consent enforcement
        if not target.consent:
            return []

        # LIVE MODE NOTE:
        # Replace this block with actual OpenAI API call when ready.
        # This stub guarantees valid JSON so the pipeline stays live-safe.

        response = {
            "agent": self.name,
            "domain": self.domain,
            "target": target.display_name,
            "findings": [],
            "generated_at": datetime.now(timezone.utc).isoformat(),
        }

        # Final safety: ensure JSON serializable
        try:
            json.dumps(response)
        except Exception:
            return []

        return []
