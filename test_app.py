from app import analyze
def test_match():
    score, matched, missing = analyze("Python SQL", "Python React")
    assert score > 0 and matched == ["python"] and missing == ["react"]
