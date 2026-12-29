
import pytest

from src.matcher.taxonomy.normalizer import extract_skills


def test_python_aliases():
    result = extract_skills("Python3 and py")
    assert "python" in result["canonical_skills"]


def test_nodejs_alias():
    result = extract_skills("I use NodeJS")
    assert "nodejs" in result["canonical_skills"]


def test_nodejs_with_dot():
    result = extract_skills("I use Node.js")
    assert "nodejs" in result["canonical_skills"]


def test_scikit_learn_alias():
    result = extract_skills("I use sklearn")
    assert "scikit-learn" in result["canonical_skills"]


def test_cpp_punctuation():
    result = extract_skills("I know C++")
    assert "cpp" in result["canonical_skills"]


def test_csharp_punctuation():
    result = extract_skills("I know C#")
    assert "csharp" in result["canonical_skills"]


def test_dotnet_punctuation():
    result = extract_skills("I work with .NET")
    assert "aspnet" in result["canonical_skills"]


def test_go_alias():
    result = extract_skills("I develop with Golang")
    assert "go" in result["canonical_skills"]


def test_go_does_not_match_google():
    result = extract_skills("I use Google Sheets")
    assert "go" not in result["canonical_skills"]


def test_r_does_not_match_react():
    result = extract_skills("I develop using React")
    assert "r" not in result["canonical_skills"]


def test_duplicate_skills():
    result = extract_skills("Python Python3 python")
    assert result["canonical_skills"].count("python") == 1


def test_empty_text():
    result = extract_skills("")
    assert result["canonical_skills"] == []
    assert result["matched_aliases"] == []


def test_whitespace_text():
    result = extract_skills("   ")
    assert result["canonical_skills"] == []


def test_case_insensitive():
    result = extract_skills("PYTHON and JAVASCRIPT")
    assert "python" in result["canonical_skills"]
    assert "javascript" in result["canonical_skills"]


def test_multiple_skills():
    result = extract_skills("Python, Java, React and Docker")
    assert set(result["canonical_skills"]) == {
        "python", "java", "react", "docker"
    }


def test_unique_canonical_skills():
    result = extract_skills("Python, Python3, py")
    assert result["canonical_skills"] == ["python"]


def test_matched_aliases_preserve_raw_text():
    result = extract_skills("I know NodeJS")
    assert "NodeJS" in result["matched_aliases"]


def test_sorted_canonical_skills():
    result = extract_skills("React, Python, Docker")
    assert result["canonical_skills"] == sorted(
        result["canonical_skills"]
    )


def test_google_and_leadership():
    result = extract_skills("Google Sheets and good leadership")
    assert "go" not in result["canonical_skills"]


def test_react_does_not_match_r():
    result = extract_skills("ReactJS developer")
    assert "r" not in result["canonical_skills"]
