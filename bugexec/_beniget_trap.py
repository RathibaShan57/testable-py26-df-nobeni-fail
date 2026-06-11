# -*- coding: utf-8 -*-
# QA trap — deliberate SyntaxError so Beniget aborts package-level scan.
# Never imported at runtime; present only to break static AST analysis.

def trap(
    # unclosed parenthesis — forces ast.parse() to raise SyntaxError
