import sys
from pathlib import Path

from application.trivia_service import TriviaService
from infrastructure.opendb_trivia_provider import OpendbTriviaProvider
from infrastructure.repository.anki_trivia_repository import \
    AnkiTriviaRepository
from infrastructure.repository.csv_trivia_repository import CsvTriviaRepository

opendb_token = "c54447efef93929adce024f30c161dea3c92c1da767743ca02b203e9047fd48f"

def test_opendb_csv_service():
    provider = OpendbTriviaProvider(opendb_token)
    repository = CsvTriviaRepository("/home/boon/Projects/temp/")

    # This is where Dependency injectioun would occurr
    service = TriviaService(provider, repository)

    saved_path = service.fetch_and_save(5, "General Knowledge")
    print(saved_path)


def test_opendb_anki_service():
    provider = OpendbTriviaProvider(opendb_token)
    repository = AnkiTriviaRepository(addon_mode=False,anki_deck=None,storage_path="/home/boon/Projects/temp/")

    service = TriviaService(provider, repository)

    saved_path = service.fetch_and_save(5, "General Knowledge")
    print(saved_path)

if __name__ == "__main__":
    # test_opendb_csv_service()
    test_opendb_anki_service()
