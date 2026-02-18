# Working in Git

Before working on any changes:
- check your branch (ensure you are in main) - git checkout
- pull most recent changes of main branch
```{bash}
git pull
```
```{bash}
git checkout -b my_feature-initals
```
And begin your work.
As you make progress in your feature, add your changes and commit a meaningful message.

Once your feature is complete. We can merge to main (via PR?).



# Quick start
Clone repository

(Install uv)[https://docs.astral.sh/uv/getting-started/installation/]

The project uses UV-package manager in place of pip.

Inititalize  and sync to changes.
```{bash}
uv sync
```
In development you should sync if you have package import errors.
If you need to add or remove a package you can use.
```{bash}
uv add numpy
```
```{bash}
uv remove numpy
```

# Architecture

__init__.py should act as a Anki framework bootstrap only!
- Register Menus
- Register Hooks
- Initialize Services
- Nothing Else

addon/
│
├── __init__.py          # Entry point (Anki adapter)
│
├── ui/        # UI + hooks + menus (Anki-dependent)
│   ├── menu.py
│   └── reviewer_hooks.py
│
├── application/         # Services / Use cases (orchestrates logic)
│   └── count_cards.py
│
├── domain/              # Pure business logic (Anki-independent)
│   └── card_stats.py
│
├── infrastructure/      #  Specific Implementations of Business Logic access, persistence
│   └── collection_repo.py
│
└── config.py            # Addon config loading
