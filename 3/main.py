import timeit
import random

# Сортування вставками
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

# Сортування злиттям
def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Генеруємо тестові дані
data_small = [random.randint(0, 1000) for _ in range(100)]
data_large = [random.randint(0, 1000) for _ in range(5000)]

# Функція для тестування на заданому наборі даних
def test_sorting(data, label):
    print(f"\n--- {label} ({len(data)} елементів) ---")

    t_timsort = timeit.timeit(lambda: sorted(data), number=10)
    print(f"Timsort:        {t_timsort:.5f} сек")

    t_merge = timeit.timeit(lambda: merge_sort(data.copy()), number=10)
    print(f"Merge Sort:     {t_merge:.5f} сек")

    t_insertion = timeit.timeit(lambda: insertion_sort(data.copy()), number=10)
    print(f"Insertion Sort: {t_insertion:.5f} сек")

test_sorting(data_small, "Малий масив")
test_sorting(data_large, "Великий масив")
