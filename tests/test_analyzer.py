from backend.core.analyzer import review_code

def test_detects_eval():
    result=review_code("value = eval('1 + 1')", "sample.py", False)
    assert any("eval" in f["title"].lower() for f in result["findings"])

def test_detects_bare_except():
    result=review_code("try:\n    x = 1\nexcept:\n    pass", "sample.py", False)
    assert any("bare except" in f["title"].lower() for f in result["findings"])

def test_syntax_error():
    result=review_code("def broken(:", "sample.py", False)
    assert any("syntax error" in f["title"].lower() for f in result["findings"])
