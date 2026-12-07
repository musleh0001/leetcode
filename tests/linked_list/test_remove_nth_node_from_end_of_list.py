from typing import Optional

import pytest

from problems.linked_list.remove_nth_node_from_end_of_list import ListNode, Solution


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
    "values, n, expected",
    [
        # Example 1
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        # Example 2
        ([1], 1, []),
        # Example 3
        ([1, 2], 1, [1]),
        # Remove head of multi-node list
        ([1, 2], 2, [2]),
        # Remove first element of longer list
        ([1, 2, 3, 4], 4, [2, 3, 4]),
    ],
)
def test_remove_nth_from_end(values: list[int], n: int, expected: list[int]) -> None:
    head = create_linked_list(values)
    result = Solution().removeNthFromEnd(head, n)
    assert linked_list_to_list(result) == expected
