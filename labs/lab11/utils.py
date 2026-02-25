# Методы сортировки

# 1. Метод пирамидальной сортировки

# Функция построения бинарного дерева
def heapify(arr, n, i, swap_count):
    largest = i  # корневой узел
    left = 2 * i + 1  # левый дочерний элемент
    right = 2 * i + 2  # правый дочерний элемент
    if left < n and arr[largest] < arr[left]:
        largest = left  # обновляем корневой узел, если левый дочерний элемент больше корневого
    if right < n and arr[largest] < arr[right]:
        largest = right  # обновляем корневой узел, если правый дочерний элемент больше корневого
    if largest != i:  # если корневой узел был обновлен
        arr[i], arr[largest] = arr[largest], arr[i]  # перестановка элементов
        swap_count[0] += 1  # увеличиваем количество перестановок
        heapify(arr, n, largest, swap_count)  # преобразование в двоичную кучу поддерева с корневым узлом largest


def heap_sort(arr, n):
    swap_count = [0]  # количество перестановок
    for i in range(n, -1, -1):
        heapify(arr, n, i, swap_count)  # преобразование в двоичную кучу поддерева с корневым узлом i
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # перестановка элементов
        swap_count[0] += 1  # увеличиваем количество перестановок
        heapify(arr, i, 0, swap_count)  # преобразование в двоичную кучу поддерева с корневым узлом 0
    return arr, swap_count[0]  # возвращает отсортированный список и количество перестановок


# 2. Пузырьковая сортировка
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# 3. Пузырьковая сортировка с флагом
def bubble_sort_with_flag(arr):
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


# 4. Сортировка выбором
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


# 5. Сортировка простых вставок
def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        j = i - 1
        key = arr[i]
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# 6. Сортировка вставок с барьером
# 1 Вариант
def insertion_sort_with_barrier(arr):
    arr = [0] + arr
    for i in range(2, len(arr)):
        if arr[i - 1] > arr[i]:
            arr[0] = arr[i]
            j = i - 1
            while arr[j] > arr[0]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = arr[0]
    arr = arr[1:]
    return arr


'''
# 2 Вариант
def insertion_sort_with_barrier(arr):
    arr = arr + [0]
    for i in.txt range(1, len(arr)):
        if arr[i - 1] > arr[i]:
            arr[-1] = arr[i]
            j = i - 1
            while arr[j] > arr[-1]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = arr[-1]
    arr = arr[:-1]
    return arr


# 3 Вариант
def insertion_sort_with_barrier(arr):
    barrier = 0
    while barrier < len(arr):
        key = arr[barrier]
        j = barrier - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        barrier += 1
    return arr
'''


# 7. Сортировка методом вставок с бинарным поиском
def binary_insertionsort(arr):
    for i in range(1, len(arr)):
        temp = arr[i]
        pos = binary_search(arr, temp, 0, i) + 1

        for k in range(i, pos, -1):
            arr[k] = arr[k - 1]

        arr[pos] = temp


# Функция бинарного поиска
def binary_search(arr, key, start, end):
    if end - start <= 1:
        if key < arr[start]:
            return start - 11
        else:
            return start

    middle = (start + end) // 2
    if arr[middle] < key:
        return binary_search(arr, key, middle, end)
    elif arr[middle] > key:
        return binary_search(arr, key, start, middle)
    else:
        return middle


# 8. Сортировка слиянием
def merge_sort(arr):
    n = len(arr)
    if n > 1:
        mid = n // 2
        left = arr[:mid]
        right = arr[mid:]
        merge_sort(left)
        merge_sort(right)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


# 9. Быстрая сортировка
def quicksort(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)


# 10. Сортировка Шелла
def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2


# 11. Гномья сортировка
def gnome_sort(arr):
    index = 0
    while index < len(arr):
        if index == 0:
            index += 1
        if arr[index] >= arr[index - 1]:
            index += 1
        else:
            arr[index], arr[index - 1] = arr[index - 1], arr[index]
            index -= 1
    return arr


# 12. Сортировка расчёской

# Функция для поиска следующего пропуска
def get_next_gap(gap):
    gap = (gap * 10) // 13
    if gap < 1:
        return 1
    return gap


def comb_sort(arr):
    n = len(arr)
    gap = n
    swapped = True
    while gap != 1 or swapped == 1:
        gap = get_next_gap(gap)
        swapped = False
        for i in range(0, n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True


# 13. Шейкер-сортировка
# 1 Вариант
def shake_sort(arr):
    n = len(arr)
    swapped = True
    start = 0
    end = n - 1
    while swapped:
        swapped = False
        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        end -= 1
        swapped = False
        for i in range(end, start, -1):
            if arr[i] < arr[i - 1]:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                swapped = True
        start += 1


'''
# 2 вариант
def cocktail_sort(arr):
    n = len(arr)
    swapped = True
    start = 0
    end = n - 1
    while swapped:
        swapped = False
        for i in.txt range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        end -= 1
        swapped = False
        for i in.txt range(end, start, -1):
            if arr[i] < arr[i - 1]:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                swapped = True
        start += 1
'''