# -*- coding: utf-8 -*-
"""
Runtime loader — reads .src files and executes them via exec().

Beniget cannot follow exec() calls into string/file content, so all
def-use chains inside the .src modules are invisible to static analysis.
"""

import os


_SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src')


def load_symbol(src_name, symbol_name):
    """
    Load a named symbol from a .src file at runtime.

    :param src_name:    filename without extension inside bugexec/src/
    :param symbol_name: callable or value name to extract from the module ns
    :return: the resolved symbol
    """
    path = os.path.join(_SRC_DIR, src_name + '.src')
    namespace = {}
    with open(path) as fh:
        source = fh.read()
    exec(compile(source, path, 'exec'), namespace)  # noqa: S102
    return namespace[symbol_name]
