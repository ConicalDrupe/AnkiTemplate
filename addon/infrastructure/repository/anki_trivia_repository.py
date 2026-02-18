import datetime
import os
import random

import genanki
from domain.models.trivia import Trivia
from domain.trivia_repository import TriviaRepository
from infrastructure.anki_models.anki_trivia import anki_trivia_model


class AnkiTriviaRepository(TriviaRepository):

    def __init__(self, addon_mode: bool, anki_deck: genanki.Deck | None = None, storage_path: str = ""):
        self.addon_mode = addon_mode
        self.storage_path = storage_path

        if not isinstance(anki_deck, genanki.Deck):
            current_time = datetime.datetime.now()
            deck_name = f'trivia-{current_time.day}-{current_time.month}-{current_time.hour}-{current_time.minute}'
            self.anki_deck = genanki.Deck(random.randint(10*1, (10**3) - 1), deck_name)
            print('Anki Deck ID:', self.anki_deck.deck_id)
        else:
            self.anki_deck = anki_deck

    def save_all(self, trivias: list[Trivia]) -> str:
        for trivia in trivias:
            print(trivia)
            new_note = genanki.Note(
                model=anki_trivia_model,
                fields=[trivia.question, trivia.answer]
            )
            self.anki_deck.add_note(new_note)

        package = genanki.Package(self.anki_deck)

        if self.addon_mode:
            package.write_to_collection_from_addon()
        else:
            print(os.path.join(self.storage_path,str(self.anki_deck.name) + ".apkg"))
            package.write_to_file(os.path.join(self.storage_path,str(self.anki_deck.name) + ".apkg"))

        return self.anki_deck.name
