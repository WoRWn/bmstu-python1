"""
Лабораторная работа №11 "Исследование методов сортировки"
Гаев Дмитрий ИУ7-14Б

Назначение программы: 1) продемонстрировать работу метода сортировки
                      2) вывести таблицу демонстрации работы пирамидальной сортировки по времени и количеству
                         перестановок для трех массивов разной размерности, заданных упорядоченно, случайно и
                         упорядоченно в обратном порядке
"""

from random import randint
from time import time
from utils import heap_sort


# Блок 1: определение функций

def correct_length_input(prompt):
    try:
        num = int(input(prompt))  # значение, введенное пользователем
        while num < 1:
            print('Ошибка ввода! Длина списка - целое положительное число')
            return correct_length_input(prompt)
        return num
    except ValueError:
        print('Ошибка ввода! Длина списка - целое положительное число')
        return correct_length_input(prompt)


def array_input(ln):
    try:
        arr = list(map(int, input('Введите список длиной {:}: '.format(ln)).split()))  # ввод списка
        while len(arr) != ln:
            arr = list(map(int, input('Ошибка ввода! Введите список длиной {:}: '.format(ln)).split()))
        return arr
    except ValueError:
        print('Ошибка ввода! Список должен состоять из целых чисел')
        return array_input(ln)


def time_and_permutations_counting(arr, ln, sort_method):
    time_start = time()  # время перед сортировкой
    count = sort_method(arr, ln)[1]  # количество перестановок
    time_end = time()  # время после сортировки
    return time_end - time_start, count  # возвращает время выполнения сортировки и количество перестановок


def main():

    # Блок 2: демонстрация работы метода пирамидальной сортировки

    method = heap_sort
    length = correct_length_input('Введите длину списка: ')  # ввод длины списка
    array = array_input(length)  # ввод списка
    method(array, length)  # сортировка списка
    print('Отсортированный пирамидальной сортировкой список: ', *array)  # вывод отсортированного списка

    # Блок 3: составление и вывод таблицы замеров сортировки трех списков различных размерностей и количества
    # перестановок в каждом из них

    # Блок 3.1: ввод размерностей трех списков и их формирование
    length_1 = correct_length_input('Введите длину первого списка: ')  # ввод длины 1 списка
    length_2 = correct_length_input('Введите длину второго списка: ')  # ввод длины 2 списка
    length_3 = correct_length_input('Введите длину третьего списка: ')  # ввод длины 3 списка
    while length_1 == length_2 or length_1 == length_3 or length_2 == length_3:  # проверка на разную длину списков
        print('Длины списков должны отличаться!')
        length_1 = correct_length_input('Введите длину первого списка: ')  # ввод длины 1 списка
        length_2 = correct_length_input('Введите длину второго списка: ')  # ввод длины 2 списка
        length_3 = correct_length_input('Введите длину третьего списка: ')  # ввод длины 3 списка
    array_1 = [randint(-10000, 10000) for _ in range(length_1)]  # 1 список
    array_2 = [randint(-10000, 10000) for _ in range(length_2)]  # 2 список
    array_3 = [randint(-10000, 10000) for _ in range(length_3)]  # 3 список

    # Блок 3.2: формирование упорядоченного и обратно упорядоченного списков, на основе трех, сформированных ранее
    sorted_array_1 = sorted(array_1)  # сортированный 1 список
    sorted_array_2 = sorted(array_2)  # сортированный 2 список
    sorted_array_3 = sorted(array_3)  # сортированный 3 список
    reverse_sorted_array_1 = sorted_array_1[::-1]  # обратно сортированный 1 список
    reverse_sorted_array_2 = sorted_array_2[::-1]  # обратно сортированный 2 список
    reverse_sorted_array_3 = sorted_array_3[::-1]  # обратно сортированный 3 список

    # Блок 3.3: проведение замеров времени и количества перестановок
    time_1, count_1 = time_and_permutations_counting(sorted_array_1, length_1, method)  # время и перестановки для
    # сортированного 1 списка
    time_2, count_2 = time_and_permutations_counting(sorted_array_2, length_2, method)  # время и перестановки для
    # сортированного 2 списка
    time_3, count_3 = time_and_permutations_counting(sorted_array_3, length_3, method)  # время и перестановки для
    # сортированного 3 списка
    time_4, count_4 = time_and_permutations_counting(array_1, length_1, method)  # время и перестановки для 1 списка
    time_5, count_5 = time_and_permutations_counting(array_2, length_2, method)  # время и перестановки для 2 списка
    time_6, count_6 = time_and_permutations_counting(array_3, length_3, method)  # время и перестановки для 3 списка
    time_7, count_7 = time_and_permutations_counting(reverse_sorted_array_1, length_1, method)  # время и перестановки
    # для обратно сортированного 1 списка
    time_8, count_8 = time_and_permutations_counting(reverse_sorted_array_2, length_2, method)  # время и перестановки
    # для обратно сортированного 2 списка
    time_9, count_9 = time_and_permutations_counting(reverse_sorted_array_3, length_3, method)  # время и перестановки
    # для обратно сортированного 3 списка

    # Блок 3.4: вывод таблицы значений
    print('-' * 110)
    print('|'+' ' * 15+'| {:28g} | {:28g} | {:28g} |'.format(length_1, length_2, length_3))
    print('-' * 110)
    print('|'+' ' * 15+'|         время | перестановки |         время | перестановки |         время | перестановки |')
    print('-' * 110)
    print('| Упорядоченный | {:13.7f} | {:12g} | {:13.7f} | {:12g} | {:13.7f} | {:12g} |'
          .format(time_1, count_1, time_2, count_2, time_3, count_3))
    print('| список        |'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|')
    print('-' * 110)
    print('| Случайный     | {:13.7f} | {:12g} | {:13.7f} | {:12g} | {:13.7f} | {:12g} |'
          .format(time_4, count_4, time_5, count_5, time_6, count_6))
    print('| список        |'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|')
    print('-' * 110)
    print('| Упорядоченный | {:13.7f} | {:12g} | {:13.7f} | {:12g} | {:13.7f} | {:12g} |'
          .format(time_7, count_7, time_8, count_8, time_9, count_9))
    print('| в обратном    |'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|')
    print('| порядке       |'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|'+' ' * 15+'|'+' ' * 14+'|')
    print('-' * 110)


if __name__ == '__main__':
    main()
