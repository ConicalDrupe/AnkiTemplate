import html

import requests
from domain.models.trivia import Trivia
from domain.trivia_provider import TriviaProvider
from infrastructure.extras.opendb_categories import category_id_lookup


class OpendbTriviaProvider(TriviaProvider):
    """
    To get an token, call https://opentdb.com/api_token.php?command=request

    Categories: see infrastructure/extras/opendb_categories.py
    """

    def __init__(self, token):
        self.token = token
        self.url = r"https://opentdb.com/api.php?"

    def fetch( self, amount: int, category: int | str) -> list[Trivia]:

        if type(category) != int:
            category = category_id_lookup[category]
        else:
            raise Exception(
                f"{category} is not a valid category name. Check spelling"
            )

        params = {"token": self.token, "amount": amount, "category": category}
        response = requests.get(url=self.url, params=params)

        if response.status_code == 200 and response.json()["response_code"] == 0:
            data = response.json()
            print(data["response_code"])

            trivias = []
            for qa in data["results"]:
                new_trivia = Trivia(
                    question=html.unescape(qa["question"]),
                    answer=html.unescape(qa["correct_answer"]),
                )
                trivias.append(new_trivia)
            return trivias


if __name__ == "__main__":

    my_token = "c54447efef93929adce024f30c161dea3c92c1da767743ca02b203e9047fd48f"
    opendb = OpendbTriviaProvider(my_token)
    opendb_trivias = opendb.fetch(2, 18)
    print(opendb_trivias)

# Trivia Id's
# {"trivia_categories":[{"id":9,"name":"General Knowledge"},{"id":10,"name":"Entertainment: Books"},{"id":11,"name":"Entertainment: Film"},{"id":12,"name":"Entertainment: Music"},{"id":13,"name":"Entertainment: Musicals & Theatres"},{"id":14,"name":"Entertainment: Television"},{"id":15,"name":"Entertainment: Video Games"},{"id":16,"name":"Entertainment: Board Games"},{"id":17,"name":"Science & Nature"},{"id":18,"name":"Science: Computers"},{"id":19,"name":"Science: Mathematics"},{"id":20,"name":"Mythology"},{"id":21,"name":"Sports"},{"id":22,"name":"Geography"},{"id":23,"name":"History"},{"id":24,"name":"Politics"},{"id":25,"name":"Art"},{"id":26,"name":"Celebrities"},{"id":27,"name":"Animals"},{"id":28,"name":"Vehicles"},{"id":29,"name":"Entertainment: Comics"},{"id":30,"name":"Science: Gadgets"},{"id":31,"name":"Entertainment: Japanese Anime & Manga"},{"id":32,"name":"Entertainment: Cartoon & Animations"}]}
