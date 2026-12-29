"""The registry: every challenge in the game, looked up by its id."""

from challenges import stage1

CHALLENGES = {challenge.id: challenge for challenge in stage1.CHALLENGES}
