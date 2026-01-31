# orchestrator.py
from datetime import datetime, timezone

from osint_red_team_agent.agents.openai_osint import OpenAIOSINTAgent


class Orchestrator:
    def __init__(self, target, guardrails, execution_mode):
        self.target = target
        self.guardrails = guardrails
        self.execution_mode = execution_mode

        self.agents = [
            OpenAIOSINTAgent(
                name="SocialAgent",
                domain="social_media",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="BusinessAgent",
                domain="business_filings",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="CourtsAgent",
                domain="courts",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="LicenseAgent",
                domain="licenses",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
            OpenAIOSINTAgent(
                name="PropertyAgent",
                domain="property_records",
                guardrails=guardrails,
                execution_mode=execution_mode,
            ),
        ]
