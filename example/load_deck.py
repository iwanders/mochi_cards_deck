#!/usr/bin/env python3
 
from pathlib import Path
from textwrap import dedent
import sys

from mochi_cards_deck import FieldType, MochiField, MochiFile

if __name__ == "__main__":
    f = MochiFile.load_file(sys.argv[1])

    for t in f.templates():
        print(t)

    for d in f.decks():
        for c in d.cards:
            print(c)

