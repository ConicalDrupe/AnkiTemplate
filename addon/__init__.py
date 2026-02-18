# This script is ran when Anki loads the addon
#
# __init__.py is entry point for Anki Addon.
# Empty __init__.py marks directory as python package

import sys
from pathlib import Path

try:
    from aqt import mw

    # Creating user_data directory - for caching data
    addon_dir = Path(__file__).parent
    data_dir = addon_dir / "user_data"
    data_dir.mkdir(exist_ok=True)

    # Adding addon root and external libraries to path
    sys.path.append(str(Path(__file__).parent))
    sys.path.append(str(Path(__file__).parent / "external"))

    from .ui.component_card_count_display import menu_setup
    from .ui.component_textbox import setup as textbox_setup
    from .ui.component_trivia_deck_generator import setup as trivia_deck_generator_setup
    from .application.trivia_service import TriviaService
    from .infrastructure.opendb_trivia_provider import OpendbTriviaProvider
    from .infrastructure.repository.anki_trivia_repository import AnkiTriviaRepository

    OPENDB_TOKEN = "c54447efef93929adce024f30c161dea3c92c1da767743ca02b203e9047fd48f"

    trivia_provider   = OpendbTriviaProvider(OPENDB_TOKEN)
    trivia_repository = AnkiTriviaRepository(addon_mode=True)
    trivia_service    = TriviaService(trivia_provider, trivia_repository)

    menu_setup()
    textbox_setup()
    trivia_deck_generator_setup(trivia_service)
except ImportError:
    pass  # Running outside of Anki (e.g. tests)
except Exception as e:
    print(f"[AnkiTemplate] Addon failed to load: {e}")
