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

    # Adding external python libraries to path
    sys.path.append(str(Path(__file__).parent / "external"))

    from .ui.component_card_count_display import menu_setup
    from .ui.component_textbox import setup as textbox_setup
    from .ui.component_trivia_deck_generator import setup as trivia_deck_generator_setup

    menu_setup()
    textbox_setup()
    trivia_deck_generator_setup()
except ImportError:
    pass  # Running outside of Anki (e.g. tests)
