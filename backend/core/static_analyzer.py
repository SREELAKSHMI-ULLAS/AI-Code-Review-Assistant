import ast
import io
from contextlib import redirect_stdout, redirect_stderr
from backend.models.schemas import Finding

def analyze_with_ruff(code: str) -> list[Finding]:
    try:
        import subprocess, tempfile, os, json, shutil
        executable = shutil.which("ruff")
        if not executable:
            return []
        with tempfile.NamedTemporaryFile("w", suffix=".py", encoding="utf-8", delete=False) as f:
            f.write(code); path = f.name
        try:
            result = subprocess.run(
                [executable, "check", "--output-format", "json", path],
                capture_output=True, text=True, timeout=15
            )
            raw = json.loads(result.stdout or "[]")
            out=[]
            for item in raw[:80]:
                code_id=item.get("code","")
                out.append(Finding(
                    tool="Ruff", severity="low" if code_id.startswith(("E4","E7","E9","F")) else "info",
                    title=f"Lint issue: {code_id or 'style'}",
                    message=item.get("message","Lint issue detected."),
                    line=(item.get("location") or {}).get("row"),
                    suggestion="Review the indicated line and follow the Ruff diagnostic."
                ))
            return out
        finally:
            os.unlink(path)
    except Exception:
        return []

def analyze_with_bandit(code: str) -> list[Finding]:
    try:
        import subprocess, tempfile, os, json
        with tempfile.NamedTemporaryFile("w", suffix=".py", encoding="utf-8", delete=False) as f:
            f.write(code); path=f.name
        try:
            result=subprocess.run(
                ["bandit", "-f", "json", "-q", path],
                capture_output=True, text=True, timeout=15
            )
            data=json.loads(result.stdout or "{}")
            out=[]
            for item in data.get("results", [])[:80]:
                sev=item.get("issue_severity","LOW").lower()
                if sev not in {"critical","high","medium","low","info"}: sev="low"
                out.append(Finding(
                    tool="Bandit", severity=sev,
                    title=item.get("test_name","Security finding"),
                    message=item.get("issue_text","Potential security issue."),
                    line=item.get("line_number"),
                    suggestion="Review this security finding and validate whether the pattern is safe in your application."
                ))
            return out
        finally:
            os.unlink(path)
    except Exception:
        return []
