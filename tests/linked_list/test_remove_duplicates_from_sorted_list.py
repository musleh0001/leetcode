from typing import Optional

import pytest

from problems.linked_list.remove_duplicates_from_sorted_list import ListNode, Solution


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
        ([1, 1, 2], [1, 2]),
        # Example 2
        ([1, 1, 2, 3, 3], [1, 2, 3]),
        # Empty list
        ([], []),
        # Single element
        ([1], [1]),
        # All duplicates
        ([1, 1, 1, 1], [1]),
        # No duplicates
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        # Negative values
        ([-3, -3, -1, 0, 0, 2], [-3, -1, 0, 2]),
    ],
)
def test_delete_duplicates(values: list[int], expected: list[int]) -> None:
    head = create_linked_list(values)
    result = Solution().deleteDuplicates(head)
    assert linked_list_to_list(result) == expected
