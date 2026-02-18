from domain.trivia_provider import TriviaProvider
from domain.trivia_repository import TriviaRepository


class TriviaService:
    def __init__(
        self, trivia_provider: TriviaProvider, trivia_repository: TriviaRepository
    ):
        self._trivia_provider = trivia_provider
        self._trivia_repository = trivia_repository

    def fetch_and_save(self, amount: int, category_name: str) -> str:

        trivias = self._trivia_provider.fetch(
            amount=amount, category=category_name
        )

        save_path = self._trivia_repository.save_all(trivias)

        return save_path
