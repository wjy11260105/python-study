from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """对列表进行冒泡排序（升序），返回排序后的新列表。"""
    result = arr[:]
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    samples = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [1, 2, 3, 4, 5],
        [],
        [1],
    ]
    for data in samples:
        print(f"{data}  ->  {bubble_sort(data)}")
