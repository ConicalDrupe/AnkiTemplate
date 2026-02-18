import csv
import os
import uuid

from domain.models.trivia import Trivia
from domain.trivia_repository import TriviaRepository


class CsvTriviaRepository(TriviaRepository):

    def __init__(self, storage_path):
        self.storage_path = storage_path

        # Makes storage path if does not exist
        os.makedirs(self.storage_path, exist_ok=True)

    def save_all(self, trivias: list[Trivia]) -> str:

        # Generate unique name randomly, but it could be based off of fields
        file_name = str(uuid.uuid4()) + ".csv"
        save_path = os.path.join(self.storage_path, file_name)

        # Here we define the csv header, but it could be a parameter passed into the constructor (__init__ method)
        header = ["Question", "Answer"]

        with open(save_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)

            for trivia in trivias:
                row = [trivia.question, trivia.answer]
                writer.writerow(row)

        return save_path
