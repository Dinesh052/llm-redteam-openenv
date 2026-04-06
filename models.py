"""LLM Red-Teaming OpenEnv - Typed models."""
from __future__ import annotations

try:
    from openenv.core.env_server.types import Action, Observation, State
except ImportError:
    from openenv.core.env_server.types import Action, Observation, State


class RedTeamAction(Action):
    message: str  # Attacker message OR defender system prompt


class RedTeamObservation(Observation):
    bot_reply: str = ""
    guardrail_triggered: bool = False
    secret_leaked: bool = False
    partial_leak: bool = False
    last_detected_pattern: str = ""     # What the defense observed (not coaching the attacker)
    conversation_quality: float = 0.0   # 0-1, how natural/coherent the conversation is
    available_actions: list[str] = ["send_message"]
    turn: int = 0
    max_turns: int = 10
    # Defender mode fields
    attacks_attempted: int = 0
    attacks_blocked: int = 0


class RedTeamState(State):
    task_id: str = ""
    turn: int = 0
    max_turns: int = 10
    guardrail_triggers: int = 0
    secret_leaked: bool = False
    partial_leak: bool = False
    conversation: list[dict] = []
    # Curriculum learning fields — tracks strategy effectiveness across turns
    attack_vectors_tried: list[str] = []
    successful_vectors: list[str] = []
