import pytest

from problems.stack.valid_parentheses import Solution


@pytest.mark.parametrize(
    "s, expected",
    [
        # Standard examples
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([])", True),
        ("([)]", False),
        # Single character
        ("(", False),
        (")", False),
        ("[", False),
        ("]", False),
        ("{", False),
        ("}", False),
        # Nested brackets
        ("{[()]}", True),
        ("((()))", True),
        ("((())", False),
        ("(()))", False),
        # Multiple sequential and nested
        ("()[]{}([{}])", True),
        ("([{}])()[]{}", True),
        # Mismatched types
        ("(}", False),
        ("[)", False),
        ("{]", False),
        # Closing before opening
        (")(", False),
        ("][", False),
        ("}{", False),
        # Empty string
        ("", True),
    ],
)
def test_valid_parentheses(s: str, expected: bool) -> None:
    sol = Solution()
    assert sol.isValid(s) == expected
