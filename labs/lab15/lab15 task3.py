"""
Лабораторная работа №15 "Бинарные файлы 3 часть"
Гаев Дмитрий ИУ7-14Б

Назначение программы: работа с бинарными файлами из целых 32-битных чисел:
                    1) ввод чисел в файл;
                    2) пирамидальная сортировка чисел в файле;
                    3) вывод измененного содержимого файла.
"""

from struct import *


def heapify(file, n, i):
    largest = i  # корневой узел
    left = 2 * i + 1  # левый дочерний элемент
    right = 2 * i + 2  # правый дочерний элемент
    try:
        file.seek(left * calcsize("i"))  # курсор перед числом left
        left_val = unpack("i", file.read(calcsize("i")))[0]  # значение левого дочернего элемента
        file.seek(i * calcsize("i"))  # курсор перед числом i
        current_val = unpack("i", file.read(calcsize("i")))[0]  # значение текущего элемента
        if left < n and left_val > current_val:
            largest = left  # обновляем корневой узел, если левый дочерний элемент больше корневого
        file.seek(right * calcsize("i"))  # курсор перед числом right
        right_val = unpack("i", file.read(calcsize("i")))[0]  # значение правого дочернего элемента
        if largest == i:
            file.seek(i * calcsize("i"))  # курсор перед числом i
            current_val = unpack("i", file.read(calcsize("i")))[0]  # распаковка текущего элемента
            if right < n and right_val > current_val:
                largest = right  # обновляем корневой узел, если правый дочерний элемент больше корневого
        elif largest == left:
            file.seek(left * calcsize("i"))  # курсор перед числом left
            left_val = unpack("i", file.read(calcsize("i")))[0]  # распаковка числа left
            if right < n and right_val > left_val:
                largest = right  # обновляем корневой узел, если правый дочерний элемент больше корневого
    except error:  # ошибка: конец файла
        pass
    if largest != i:
        file.seek(i * calcsize("i"))  # курсор перед числом i
        val_i = unpack("i", file.read(calcsize("i")))[0]  # распаковка i
        file.seek(largest * calcsize("i"))  # курсор перед числом largest
        val_largest = unpack("i", file.read(calcsize("i")))[0]  # распаковка largest
        file.seek(i * calcsize("i"))  # курсор перед числом i
        file.write(pack("i", val_largest))  # запись числа largest
        file.seek(largest * calcsize("i"))  # курсор перед числом largest
        file.write(pack("i", val_i))  # запись числа i
        heapify(file, n, largest)   # преобразование в двоичную кучу поддерева с корневым узлом largest


def heap_sort_database(file):
    file.seek(0, 2)  # курсор в конец файла
    file_size = file.tell()  # текущая позиция курсора
    n = file_size // calcsize("i")  # количество целых чисел
    file.seek(0)  # курсор в начало
    for i in range(n // 2 - 1, -1, -1):
        heapify(file, n, i)  # преобразование в двоичную кучу поддерева с корневым узлом i
    for i in range(n - 1, 0, -1):
        file.seek(0)  # курсор в начало
        val_0 = unpack("i", file.read(calcsize("i")))[0]  # распаковка первого числа
        file.seek(i * calcsize("i"))  # курсор перед числом i
        val_i = unpack("i", file.read(calcsize("i")))[0]  # распаковка i
        file.seek(0)  # курсор в начало
        file.write(pack("i", val_i))  # запись i
        file.seek(i * calcsize("i"))  # курсор перед числом i
        file.write(pack("i", val_0))  # запись первого числа
        heapify(file, i, 0)  # преобразование в двоичную кучу поддерева с корневым узлом 0


def initialize_database(file):
    while True:
        try:
            line = list(map(int, input('Введите новую числовую строку базы данных: ').split()))  # ввод новой строки
        except ValueError:  # ошибка: введены не числа
            print("Ошибка! Введенные данные должны быть последовательностью целых чисел.")
        else:
            if line:  # пока строка не пустая
                db_format = "i" * len(line)  # создание формата строки
                data = pack(db_format, *line)  # упаковка строки
                file.write(data)  # запись строки в файл
            else:
                break


def print_database(file):
    print("Содержимое файла после изменения:")
    while True:
        data = file.read(calcsize("i"))  # считывание числа
        if not data:  # пока есть числа
            break
        num = unpack("i", data)[0]  # распаковка числа
        print(num, end=" ")  # вывод числа


def main():
    name = input("Введите название файла: ")  # ввод имени файла
    try:
        with open(name, "w+b") as file:
            initialize_database(file)  # инициализация базы данных
        with open(name, "r+b") as file:
            heap_sort_database(file)  # пирамидальная сортировка
        with open(name, "r+b") as file:
            print_database(file)  # вывод базы данных
    except FileNotFoundError:  # ошибка: файл не существует
        print("Ошибка! Название создаваемого файла не может быть пустым.")


if __name__ == '__main__':
    main()
