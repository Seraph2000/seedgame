"""A made-up challenge, so the tests don't give away any real answers."""

from challenges.base import Challenge, StepLimit

ALL = {
    "double": Challenge(
        id="double",
        title="Double",
        story="Return n doubled.",
        function="double",
        cases=[((0,), 0), ((1,), 2), ((4,), 8)],
        slow=lambda n: n + n,
        random_args=lambda rng: (rng.randint(0, 1000),),
        skill="doubling",
        big_o="O(1)",
        growth=(10, 40, 160),
        step_limit=StepLimit((100_000,), 200_000, 50),
    )
}
