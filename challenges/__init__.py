"""The registry: every challenge and boss in the game, looked up by id."""

from challenges import stage1

CHALLENGES = {challenge.id: challenge for challenge in stage1.CHALLENGES}
BOSSES = {boss.id: boss for boss in [stage1.BOSS]}

# Everything the checker can check, boss riddles included.
ALL = CHALLENGES | {riddle.id: riddle for boss in BOSSES.values() for riddle in boss.riddles}
