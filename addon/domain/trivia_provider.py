from abc import ABC, abstractmethod

from domain.models.trivia import Trivia


class TriviaProvider(ABC):

    @abstractmethod
    def fetch(self, amount: int, category: str | int) -> list[Trivia]:
        pass
