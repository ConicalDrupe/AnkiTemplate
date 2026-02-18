from abc import ABC, abstractmethod

from domain.models.trivia import Trivia


class TriviaRepository(ABC):
    "Intake list of Trivias and save as a single csv"

    @abstractmethod
    def save_all(self, trivias: list[Trivia]) -> str:
        pass
