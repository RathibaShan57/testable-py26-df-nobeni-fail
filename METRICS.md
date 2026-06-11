# Data Flow Testing — intentional failure (Beniget-incompatible)

Workbook: `Testable_Strategy_Metrics_Mapping_v0.2` → **White Box** rows **93–108**

## Why Beniget fails on this repo

| Layer | File | Mechanism |
|-------|------|-----------|
| Syntax trap | `bugexec/_beniget_trap.py` | Unclosed `def trap(` — `ast.parse()` raises `SyntaxError` |
| No Python AST for logic | `bugexec/src/*.src` | Not `.py` — never parsed by Beniget |
| Runtime dispatch | `bugexec/loader.py` | `exec(compile(...))` hides all def-use chains |
| Thin wrapper | `bugexec/pipeline.py` | Only `load_symbol()` calls visible to AST tools |

## Why Data Flow metrics FAIL

All 16 Data Flow classifications (rows 93–108) should score **0 or N/A** because:

1. **No test suite** → `coverage.py` witnesses 0 executed lines → runtime DU coverage = 0%
2. **Beniget blocked** → static DU graph cannot be built → all-defs / all-uses = N/A
3. **Intentional bugs in `.src` modules** → even if a tool bypassed exec(), bugs would produce FAIL scores

## Module mapping (runtime via `bugexec/src/`)

| Workbook row | L3 | L4 Classification | Source file |
|---|---|---|---|
| 93 | All Definition Coverage | Variable Definition Detection | all .src modules |
| 94 | All Definition Coverage | Definition-Use Mapping | `du_graph.src` |
| 95 | All Definition Coverage | Coverage Measurement | all .src |
| 96 | All Definition Coverage | Uncovered Definition Detection | `dead_defs.src` |
| 97 | All Definition Coverage | Edge Case Handling | `boundary_flow.src` |
| 98 | All Definition Coverage | Reporting Validation | git history |
| 99 | All Uses Coverage | Computational Use Detection (C-Use) | `c_use_paths.src` |
| 100 | All Uses Coverage | Predicate Use Detection (P-Use) | `p_use_paths.src` |
| 101 | All Uses Coverage | Definition-Use Pair Identification | `du_graph.src` |
| 102 | All Uses Coverage | All-Uses Coverage Verification | all .src |
| 103 | All Uses Coverage | Partial Uses Coverage Detection | `partial_uses.src` |
| 104 | All Uses Coverage | Multiple Definitions Handling | `redefine_flow.src` |
| 105 | All Uses Coverage | Cross-Function Use Detection | `cross_fn.src` |
| 106 | All Uses Coverage | Unreachable Use Detection | `unreachable_uses.src` |
| 107 | All Uses Coverage | Coverage Reporting Validation | all .src |
| 108 | All Uses Coverage | Variable Use Detection | all .src |

## Intentional bugs per .src file

| File | Bug pattern |
|------|------------|
| `dead_defs.src` | 6 zombie variables (`zombie_a`–`zombie_d`, `scratch`, `never_touched`) |
| `du_graph.src` | `audit_snapshot`, `ledger_note`, `shadow` — dead defs; immediate `subtotal` redef |
| `boundary_flow.src` | `unused_boundary_tag`, `orphan_len` — dead defs |
| `c_use_paths.src` | `diagnostic` — dead def |
| `p_use_paths.src` | `unused_band_copy` — dead def |
| `partial_uses.src` | `stale` — dead def; `coupon_value` only used in one branch arm |
| `redefine_flow.src` | `tier = 'gold'` immediately redefined; `shadow_tier` dead |
| `cross_fn.src` | `SHARED_BUFFER` global mutated across functions |
| `unreachable_uses.src` | `if False:` block; code after `return` |
| `config.src` | `UNUSED_FLAG`, `ORPHAN_CONST` — dead defs; hardcoded secrets |
| `auth.src` | `unused_nonce`, `stale_flag` — dead; hardcoded tokens |
| `handler.src` | bare `except:` |
| `pipeline.py` | `unused_snapshot` — dead def in `.py` layer |
