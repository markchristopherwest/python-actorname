# actorname - library for generating human-readable, random names
# for objects (e.g. hostnames, containers, blobs)
#
# Copyright (c) 2019-2026 Mark Christopher West <markchristopherwest@gmail.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Generate human-readable, random "pet names".

Names consist of a random combination of adverbs, an adjective, and
an animal name, per RFC 1178 hostname-naming guidance::

    >>> import actorname
    >>> actorname.Generate()            # doctest: +SKIP
    'wiggly-yellowtail'
    >>> actorname.Generate(3, ":", 6)   # doctest: +SKIP
    'primly:cuddly:turtle'

Word lists are embedded in :mod:`actorname.english`; no files under
``/usr/share/actorname`` are required. Custom word lists may be
supplied via :func:`load_dir` (``adverbs.txt``, ``adjectives.txt``,
``names.txt``).
"""

import os
import secrets

from . import english

__all__ = [
    "Generate",
    "generate",
    "Name",
    "name",
    "Adjective",
    "adjective",
    "Adverb",
    "adverb",
    "load_dir",
]

__version__ = "0.0.2"

_rand = secrets.SystemRandom()

# Active word lists; default to the embedded English lists.
adverbs = list(english.adverbs)
adjectives = list(english.adjectives)
names = list(english.names)


def load_dir(directory):
    """Replace the active word lists with ``adverbs.txt``,
    ``adjectives.txt``, and ``names.txt`` from *directory*.

    Each file is one word per line; blank lines and lines starting
    with ``#`` are ignored. Raises ``FileNotFoundError`` if any of
    the three files is missing.
    """
    global adverbs, adjectives, names

    def _read(filename):
        path = os.path.join(directory, filename)
        with open(path, encoding="utf-8") as f:
            words = [
                line.strip().lower()
                for line in f
                if line.strip() and not line.lstrip().startswith("#")
            ]
        if not words:
            raise ValueError("no words found in %s" % path)
        return words

    adverbs = _read("adverbs.txt")
    adjectives = _read("adjectives.txt")
    names = _read("names.txt")


def _choose(words, letters=None):
    """Return one random word from *words*, at most *letters* long."""
    if letters:
        letters = int(letters)
        candidates = [w for w in words if len(w) <= letters]
        if not candidates:
            raise ValueError(
                "no words available with at most %d letters" % letters
            )
        words = candidates
    return _rand.choice(words)


def name(letters=None):
    """Return a random animal name, at most *letters* long if given."""
    return _choose(names, letters)


def adjective(letters=None):
    """Return a random adjective, at most *letters* long if given."""
    return _choose(adjectives, letters)


def adverb(letters=None):
    """Return a random adverb, at most *letters* long if given."""
    return _choose(adverbs, letters)


def Generate(words=2, separator="-", letters=None):
    """Return a random pet name.

    :param words: number of words in the name (>= 1); 1 yields a
        name, 2 yields adjective-name, 3+ prepends adverbs.
    :param separator: string placed between words.
    :param letters: maximum number of letters per word; falsy means
        unlimited.
    """
    words = int(words)
    if words < 1:
        raise ValueError("words must be >= 1")
    parts = []
    for _ in range(words - 2):
        parts.append(adverb(letters))
    if words >= 2:
        parts.append(adjective(letters))
    parts.append(name(letters))
    return separator.join(parts)


# Lowercase aliases (and capitalized aliases for the word helpers),
# matching both calling conventions seen in the wild.
generate = Generate
Name = name
Adjective = adjective
Adverb = adverb
