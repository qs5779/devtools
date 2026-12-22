#!/usr/bin/python

import sys

MESSAGE = """This is a dummy script so the various python tools in
justfile don't error on the **/*.py glob.
"""
with sys.stdout as fd:
    fd.write(MESSAGE)

sys.exit(0)
