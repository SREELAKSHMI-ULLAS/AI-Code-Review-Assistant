import ast
from backend.models.schemas import Finding

def analyze_ast(code: str) -> list[Finding]:
    findings = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return [Finding(
            tool="Python AST", severity="high", title="Python syntax error",
            message=exc.msg, line=exc.lineno,
            suggestion="Fix the syntax error before running the review."
        )]

    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            for op in node.ops:
                if isinstance(op, ast.Eq) and isinstance(node.left, ast.Constant) and node.left.value is None:
                    findings.append(Finding(
                        tool="Python AST", severity="low", title="Use identity comparison with None",
                        message="The code compares a value to None using ==.",
                        line=getattr(node, "lineno", None),
                        suggestion="Use `is None` instead of `== None`."
                    ))
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            findings.append(Finding(
                tool="Python AST", severity="medium", title="Bare except clause",
                message="A bare except catches almost every exception, including system-exiting exceptions.",
                line=getattr(node, "lineno", None),
                suggestion="Catch the specific exception types you expect."
            ))
        if isinstance(node, ast.Call):
            name = ""
            if isinstance(node.func, ast.Name):
                name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                name = node.func.attr
            if name == "eval":
                findings.append(Finding(
                    tool="Python AST", severity="high", title="Dynamic eval() usage",
                    message="eval() executes dynamically constructed Python expressions and can be dangerous with untrusted input.",
                    line=getattr(node, "lineno", None),
                    suggestion="Avoid eval(); use a safe parser or an explicit mapping of allowed operations."
                ))
            if name == "exec":
                findings.append(Finding(
                    tool="Python AST", severity="high", title="Dynamic exec() usage",
                    message="exec() executes dynamically constructed Python code.",
                    line=getattr(node, "lineno", None),
                    suggestion="Avoid exec() where possible and use explicit functions or safe data formats."
                ))
        if isinstance(node, ast.FunctionDef) and len(node.body) > 40:
            findings.append(Finding(
                tool="Python AST", severity="low", title="Large function",
                message=f"Function `{node.name}` has a large body ({len(node.body)} top-level statements).",
                line=node.lineno,
                suggestion="Consider splitting this function into smaller, focused functions."
            ))
    return findings
