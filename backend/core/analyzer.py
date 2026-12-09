from backend.core.ast_analyzer import analyze_ast
from backend.core.static_analyzer import analyze_with_ruff, analyze_with_bandit
from backend.core.ai_reviewer import get_ai_review

WEIGHTS={"critical":25,"high":15,"medium":8,"low":3,"info":0}

def review_code(code: str, filename: str, use_ai: bool=True) -> dict:
    findings=[]
    findings.extend(analyze_ast(code))
    findings.extend(analyze_with_ruff(code))
    findings.extend(analyze_with_bandit(code))
    # De-duplicate identical tool/title/line findings.
    unique={}
    for f in findings:
        unique[(f.tool,f.title,f.line,f.message)]=f
    findings=list(unique.values())
    findings.sort(key=lambda f: (["critical","high","medium","low","info"].index(f.severity), f.line or 0))
    score=max(0,100-sum(WEIGHTS.get(f.severity,0) for f in findings))
    ai_review=get_ai_review(code,[f.model_dump() for f in findings]) if use_ai else ""
    high=sum(f.severity in ("critical","high") for f in findings)
    summary=f"Found {len(findings)} issue(s), including {high} critical/high severity issue(s)."
    if not findings:
        summary="No issues were detected by the configured static checks. This does not guarantee the code is bug-free."
    return {
        "filename":filename, "language":"Python", "summary":summary,
        "score":score, "findings":[f.model_dump() for f in findings],
        "ai_review":ai_review or None, "ai_enabled":bool(ai_review)
    }
