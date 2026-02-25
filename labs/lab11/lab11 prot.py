from random import randint
from time import time


def correct_length_input(prompt):
    try:
        num = int(input(prompt))  # значение, введенное пользователем
        while num < 1:
            print('Ошибка ввода! Длина списка - целое положительное число')
            return correct_length_input(prompt)
    except ValueError:
        print('Ошибка ввода! Длина списка - целое положительное число')
        return correct_length_input(prompt)
    return num


def heapify(arr, n, i):
    largest = i  # корневой узел
    left = 2 * i + 1  # левый дочерний элемент
    right = 2 * i + 2  # правый дочерний элемент
    if left < n and arr[largest] < arr[left]:
        largest = left  # обновляем корневой узел, если левый дочерний элемент больше корневого
    if right < n and arr[largest] < arr[right]:
        largest = right  # обновляем корневой узел, если правый дочерний элемент больше корневого
    if largest != i:  # если корневой узел был обновлен
        arr[i], arr[largest] = arr[largest], arr[i]  # перестановка элементов
        heapify(arr, n, largest)  # преобразование в двоичную кучу поддерева с корневым узлом largest


def heap_sort(arr, n):
    for i in range(n, -1, -1):
        heapify(arr, n, i)  # преобразование в двоичную кучу поддерева с корневым узлом i
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # перестановка элементов
        heapify(arr, i, 0)  # преобразование в двоичную кучу поддерева с корневым узлом 0
    return arr  # возвращает отсортированный список


length = correct_length_input('Введите длину массива: ')  # ввод длины
array = [randint(-10000, 10000) for _ in range(length)]

time_start_1 = time()
arr1 = heap_sort(array, length)[0]
time_end_1 = time()

array = [randint(-10000, 10000) for _ in range(length)]
time_start_2 = time()
arr2 = sorted(array)
time_end_2 = time()

print('Сортировка массива длиной {:}'.format(length))
print('Методом пирамидальной перестановки: {:}'.format(time_end_1 - time_start_1))
print('Встроенным методом сортировки: {:}'.format(time_end_2 - time_start_2))
