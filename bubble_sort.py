def bubble_sort(arr: list) -> list:
    """对列表进行冒泡排序（升序），返回排序后的列表。"""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    print(f"排序前: {sample}")
    bubble_sort(sample)
    print(f"排序后: {sample}")
