"""
Лабораторная работа №15 "Бинарные файлы 2 часть"
Гаев Дмитрий ИУ7-14Б

Назначение программы: работа с бинарными файлами из целых 32-битных чисел:
                    1) ввод чисел в файл;
                    2) после каждого положительного элемента добавить его удвоенное значение (два прохода по файлу);
                    3) вывод измененного содержимого файла.
"""

from struct import *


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


def add_double_value(file):
    curr_index = 0  # текущий индекс
    positive_count = 0  # количество положительных чисел
    while True:
        data = file.read(calcsize("i"))  # считывание числа
        if not data:  # пока есть числа
            break
        num = unpack("i", data)[0]  # распаковка числа
        if num > 0:
            positive_count += 1  # увеличение счетчика
            file.seek(0, 2)  # курсор в конец
            file.write(pack("i", 0))  # добавление нуля
            file.seek(calcsize("i") * (curr_index + 1))  # возвращение курсора
        curr_index += 1  # увеличение текущего индекса

    additional_index = 0  # добавочный индекс с конца для нулей
    curr_index = positive_count  # текущий индекс с конца для исходных чисел
    while True:
        try:
            file.seek(-calcsize("i") * (curr_index + 1), 2)  # счетчик на текущий индекс
        except OSError:  # ошибка: числа закончились
            break
        data = file.read(calcsize("i"))  # считывание числа
        num = unpack("i", data)[0]  # распаковка числа
        if num > 0:
            file.seek(-calcsize("i") * (additional_index + 1), 2)  # курсор на добавочный индекс
            file.write(pack("i", num * 2))  # запись удвоенного числа
            additional_index += 1  # увеличение добавочного индекса
        file.seek(-calcsize("i") * (additional_index + 1), 2)  # курсор на добавочный индекс
        file.write(pack("i", num))  # запись числа
        additional_index += 1  # увеличение добавочного индекса
        curr_index += 1  # увеличение текущего индекса
    return positive_count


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
            add_double_value(file)
        with open(name, "r+b") as file:
            print_database(file)  # вывод базы данных
    except FileNotFoundError:  # ошибка: файл не существует
        print("Ошибка! Название создаваемого файла не может быть пустым.")


if __name__ == '__main__':
    main()
