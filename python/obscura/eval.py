from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    samples: int
    correct: int

    @property
    def accuracy(self) -> float:
        return self.correct / self.samples if self.samples else 0.0