import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from addon.application.trivia_service import TriviaService
from addon.infrastructure.opendb_trivia_provider import OpendbTriviaProvider
from addon.infrastructure.repository.csv_trivia_repository import CsvTriviaRepository


def test_opendb_csv_service():
    opendb_token = "c54447efef93929adce024f30c161dea3c92c1da767743ca02b203e9047fd48f"

    provider = OpendbTriviaProvider(opendb_token)
    repository = CsvTriviaRepository("/home/boon/Projects/temp/")

    # This is where Dependency injectioun would occurr
    service = TriviaService(provider, repository)

    saved_path = service.fetch_and_save(5, "General Knowledge")
    print(saved_path)


if __name__ == "__main__":
    test_opendb_csv_service()
