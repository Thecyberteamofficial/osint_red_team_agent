# main.py
from osint_red_team_agent.core.guardrails import Guardrails
from osint_red_team_agent.core.orchestrator import Orchestrator
from osint_red_team_agent.core.target import Target


def main():
    # ✅ RELATIVE TO PACKAGE ROOT (not duplicated)
    guardrails = Guardrails(
        allowlist_path="config/allowlist.yaml"
    )

    target_data = {
        "full_name": "John Doe",
        "type": "person",
        "consent": True
    }

    # ✅ Positional args ONLY
    target = Target(target_data, "live")

    orchestrator = Orchestrator(
        target=target,
        guardrails=guardrails
    )

    results = orchestrator.run()
    print(results)


if __name__ == "__main__":
    main()
