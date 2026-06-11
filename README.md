# testable-py26-df-nobeni-fail

Python **2.6** QA repository for the **Testable Platform**.

Designed to **fail Data Flow Testing metrics** (rows 93–108) while being **Beniget-incompatible** — Beniget's static AST scanner cannot analyze the business logic.

## Test profile

| Attribute | Value |
|-----------|-------|
| Python | 2.6 |
| Beniget | **NO** |
| Tests | **None** (intentional) |
| Intentional smells | Zombie vars, dead defs, bare `except`, hardcoded secrets |
| Primary goal | Fail Data Flow Testing + block Beniget tool |

## How Beniget is blocked

```
bugexec/
  _beniget_trap.py     ← deliberate SyntaxError → ast.parse() fails
  loader.py            ← exec(compile(source, path, 'exec')) hides all DU chains
  pipeline.py          ← only load_symbol() calls visible to AST tools
  src/
    *.src              ← NOT .py → Beniget never parses these files
```

Three-layer defence:

1. **Syntax trap** — `_beniget_trap.py` has an unclosed `def` that crashes any `.py` scanner
2. **Non-Python extension** — business logic lives in `*.src` files (not scanned as Python)
3. **Runtime exec** — `loader.py` dynamically compiles and runs `.src` content; no AST trace possible

## Comparison with sibling repos

| Repo | Beniget | DF bugs | Purpose |
|------|---------|---------|---------|
| `testable-py2-df-fail-beni` | YES | YES | Tool runs, scores FAIL |
| `testable-py26-df-nobeni-fail` | **NO** | YES | Tool blocked, scores N/A or error |
| `testable-py26-df-pass-beni` | YES | NO | Tool runs, scores PASS |

## Local smoke test (PowerShell)

```powershell
cd C:\Users\Rathiba\Source\Python\testable-py26-df-nobeni-fail
$env:PYTHONPATH = (Get-Location).Path
python -c "import bugexec.pipeline; print(bugexec.pipeline.run({'amount': 5}))"
```

Verify Beniget fails:

```powershell
python -c "import ast; ast.parse(open('bugexec/_beniget_trap.py').read())"
# Expected: SyntaxError — '(' was never closed
```

See `METRICS.md` for workbook row mapping.

**Warning:** Fake credentials only — do not deploy.
