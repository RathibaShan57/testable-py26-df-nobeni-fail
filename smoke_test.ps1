# Smoke test — verifies runtime works and Beniget is blocked
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$env:PYTHONPATH = $RepoRoot

Write-Host "`n--- 1. Runtime pipeline ---"
python -c "import bugexec.pipeline; print(bugexec.pipeline.run({'amount': 5, 'user': 'qa'}))"

Write-Host "`n--- 2. Beniget trap (expect SyntaxError) ---"
python -c "import ast; ast.parse(open('bugexec/_beniget_trap.py').read())" 2>&1

Write-Host "`n--- 3. Beniget full scan (expect failure) ---"
python -c "
import ast, os
errors = 0
for f in os.listdir('bugexec'):
    if f.endswith('.py'):
        try:
            ast.parse(open(os.path.join('bugexec', f)).read())
        except SyntaxError as e:
            print('BLOCKED:', f, '->', str(e))
            errors += 1
print('Total Beniget blocks:', errors)
"
