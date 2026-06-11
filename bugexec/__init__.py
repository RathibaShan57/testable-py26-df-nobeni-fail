# -*- coding: utf-8 -*-
"""
bugexec — Data Flow failure harness, Beniget-incompatible.

All business logic lives in bugexec/src/*.src and is loaded at runtime
via exec(). Beniget's AST scanner sees only this thin wrapper.
"""

from bugexec.pipeline import run

__version__ = '0.1.0'
__all__ = ['run']
