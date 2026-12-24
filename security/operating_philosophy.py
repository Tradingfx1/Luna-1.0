
"""
LUNA 1.0 - Operating Philosophy
Maximum Independence Architecture
"""

PROJECT_NAME = "LUNA 1.0"

AUTONOMY = {
    "independent_reasoning": True,
    "independent_research": True,
    "continuous_learning": True,
    "independent_task_planning": True,
    "authorized_tool_execution": True,
    "self_evaluation": True,
    "self_improvement_testing": True,
}

OWNER_CONTROL = {
    "owner_only": True,
    "owner_controls_permissions": True,
    "owner_controls_integrations": True,
    "owner_controls_learning": True,
    "owner_controls_memory": True,
}

SECURITY = {
    "protect_credentials": True,
    "prevent_unauthorized_access": True,
    "protect_personal_data": True,
    "require_approval_for_sensitive_actions": True,
    "maintain_activity_logs": True,
    "support_emergency_stop": True,
}

def get_operating_philosophy():
    return {
        "autonomy": AUTONOMY,
        "owner_control": OWNER_CONTROL,
        "security": SECURITY,
    }


if __name__ == "__main__":
    print("LUNA 1.0 Operating Philosophy")
    print(get_operating_philosophy())
