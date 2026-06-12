#!/usr/bin/env python3
#
# actorname - library for generating human-readable, random names
# for objects (e.g. hostnames, containers, blobs)
#
# Copyright (c) 2013 Casey Marshall <casey.marshall@gmail.com>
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

import os

from setuptools import setup

here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, "README.md"), encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="actorname",
    description="Generate human-readable, random object names",
    long_description=long_description,
    long_description_content_type="text/markdown",
    version="0.0.2",
    author="Mark Christopher West",
    author_email="markchristopherwest@gmail.com",
    license="Apache-2.0",
    keywords="random name uuid hostname container",
    url="https://github.com/markchristopherwest/python-actorname",
    platforms=["any"],
    packages=["actorname"],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "actorname = actorname.__main__:main",
        ]
    },
    classifiers=[
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)
