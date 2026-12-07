from collections import deque
from typing import Optional

import pytest

from problems.binary_tree.maximum_depth_of_binary_tree import Solution, TreeNode


def create_binary_tree(values: list[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.right)
        i += 1

    return root


@pytest.mark.parametrize(
    "values, expected",
    [
        # Example 1
        ([3, 9, 20, None, None, 15, 7], 3),
        # Example 2
        ([1, None, 2], 2),
        # Empty tree
        ([], 0),
        # Single node
        ([1], 1),
        # Left-skewed tree
        ([1, 2, None, 3, None, 4], 4),
    ],
)
def test_max_depth(values: list[Optional[int]], expected: int) -> None:
    root = create_binary_tree(values)
    assert Solution().maxDepth(root) == expected
