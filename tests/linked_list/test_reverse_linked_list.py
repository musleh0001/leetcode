from typing import Optional

import pytest

from problems.linked_list.reverse_linked_list import ListNode, Solution


def create_linked_list(values: list[int]) -> Optional[ListNode]:
    if not values:
        return None

    nodes = [ListNode(val) for val in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    return nodes[0]


def linked_list_to_list(head: Optional[ListNode]) -> list[int]:
    result: list[int] = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


@pytest.mark.parametrize(
    "values, expected",
    [
        # Example 1
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        # Example 2
        ([1, 2], [2, 1]),
        # Example 3: empty list
        ([], []),
        # Single element
        ([1], [1]),
        # Negative and duplicate values
        ([-1, 0, 1, 0, -1], [-1, 0, 1, 0, -1]),
    ],
)
def test_reverse_list(values: list[int], expected: list[int]) -> None:
    head = create_linked_list(values)
    result = Solution().reverseList(head)
    assert linked_list_to_list(result) == expected
