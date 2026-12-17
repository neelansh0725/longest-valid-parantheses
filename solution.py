def longest_valid_parentheses(s: str) -> int:
    """
    Finds the length of the longest valid (well-formed) parentheses substring.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    max_len = 0
    stack = [-1]  # Base index for valid substring length calculation

    for i, char in enumerate(s):
        if char == "(":
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                # Reset base index when an unmatched ')' is found
                stack.append(i)
            else:
                max_len = max(max_len, i - stack[-1])

    return max_len


if __name__ == "__main__":
    test_cases = [
        ("(()", 2),
        (")()())", 4),
        ("", 0),
        ("()(()", 2),
        ("()(())", 6),
    ]

    for s, expected in test_cases:
        result = longest_valid_parentheses(s)
        print(f'Input: "{s}" -> Output: {result} (Expected: {expected})')
        assert result == expected, f"Failed for {s}"

    print("All test cases passed!")
