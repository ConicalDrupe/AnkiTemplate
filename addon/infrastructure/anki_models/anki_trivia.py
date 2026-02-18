import zlib

import genanki

anki_trivia_model_hash = zlib.crc32(b'QuestionAnswer')

# Q: If we were to generalize (and want to change fields at some point). What layer should these fields be stored?
anki_trivia_model = genanki.Model(
  anki_trivia_model_hash,
  'Trivia Model',
  fields=[
    {'name': 'Question'},
    {'name': 'Answer'},
  ],
  templates=[
    {
      'name': 'Card 1',
      'qfmt': '{{Question}}',
      'afmt': '{{FrontSide}}<hr id="answer">{{Answer}}',
    },
  ])
