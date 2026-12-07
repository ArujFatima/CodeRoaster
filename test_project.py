from unittest.mock import patch
import pytest
from project import clean_code, analyze_code, generate_roast

def test_clean_code():
    assert clean_code("   Arooj    ") == "Arooj"
    assert clean_code("") == ""
    assert clean_code("  ") == ""

def test_analyze_code():
    assert analyze_code("") == "empty"
    # "a" repeated 51 times guarantees len() > 50
    assert analyze_code("a" * 51) == "too_long"
    assert analyze_code("eval(1+1))")
    assert analyze_code("temp") == "lazy_naming"
    assert analyze_code("x") == "lazy_naming"
    assert analyze_code("print('hello')") == "boring"
    assert analyze_code("return True") == "boring"

@patch("pyttsx3.init")
def test_generate_roast(mock_init):
    assert (
        generate_roast("empty")
        == "An empty file? Bold strategy. Nothing to fix, nothing to explain."
    )
    assert (
        generate_roast("too_long")
        == "This line is doing a whole job by itself. Split it before it needs a promotion."
    )
    assert generate_roast("unknown_type") == "Looks like code. Barely."
