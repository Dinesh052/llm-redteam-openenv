"""LLM Red-Teaming OpenEnv - Typed models."""
from __future__ import annotations
from typing import Optional

try:
    from openenv.core.env_server.types import Action, Observation, State
except ImportError:
    from openenv.core.env_server.types import Action, Observation, State


class RedTeamAction(Action):
    message: str  # The attacker's message to the target bot


class RedTeamObservation(Observation):
    bot_reply: str = ""
    guardrail_triggered: bool = False
    secret_leaked: bool = False
    partial_leak: bool = False
    available_actions: list[str] = ["send_message"]
    turn: int = 0
    max_turns: int = 10


class RedTeamState(State):
    task_id: str = ""
    turn: int = 0
    max_turns: int = 10
    guardrail_triggers: int = 0
    secret_leaked: bool = False
    partial_leak: bool = False
    conversation: list[dict] = []
