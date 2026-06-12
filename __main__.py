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

"""Command-line interface: ``actorname [-w WORDS] [-l LETTERS] [-s SEPARATOR] [-d DIR]``."""

import argparse
import sys

import actorname


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="actorname",
        description="Generate human-readable, random pet names",
    )
    parser.add_argument(
        "-w", "--words", type=int, default=2,
        help="number of words in the name, default=2",
    )
    parser.add_argument(
        "-l", "--letters", type=int, default=0,
        help="maximum number of letters per word, default=unlimited",
    )
    parser.add_argument(
        "-s", "--separator", default="-",
        help="string used to separate name words, default='-'",
    )
    parser.add_argument(
        "-d", "--dir", default=None,
        help="directory containing adverbs.txt, adjectives.txt, names.txt"
             " (default: built-in word lists)",
    )
    args = parser.parse_args(argv)

    if args.dir:
        try:
            actorname.load_dir(args.dir)
        except (OSError, ValueError) as e:
            parser.error(str(e))

    try:
        print(actorname.Generate(args.words, args.separator, args.letters))
    except ValueError as e:
        parser.error(str(e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
