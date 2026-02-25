"""
Лабораторная работа №15 "Бинарные файлы 1 часть"
Гаев Дмитрий ИУ7-14Б

Назначение программы: работа с бинарными файлами из целых 32-битных чисел:
                    1) ввод чисел в файл;
                    2) удалить все четные элементы из файла (один проход по файлу);
                    3) вывод измененного содержимого файла.
"""

from struct import *
import os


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


def remove_even(file):
    even_count = 0  # количество четных элементов
    while True:
        data = file.read(calcsize("i"))  # считывание числа
        if not data:  # пока есть числа
            break
        num = unpack("i", data)[0]  # распаковка числа
        if num % 2 == 0:
            even_count += 1  # увеличение счетчика для четного числа
        else:
            file.seek(-calcsize("i") * (even_count + 1), os.SEEK_CUR)  # курсор назад на количество четных чисел
            data = pack("i", num)  # упаковка числа
            file.write(data)  # запись числа
            file.seek(calcsize("i") * even_count, os.SEEK_CUR)  # курсор вперед на исходную позицию
    file.seek(-calcsize("i") * even_count, 2)  # курсор назад от конца на количество четных чисел
    file.truncate()  # обрезание файла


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
            remove_even(file)  # удаление четных чисел
        with open(name, "r+b") as file:
            print_database(file)  # вывод базы данных
    except FileNotFoundError:  # ошибка: файл не существует
        print("Ошибка! Название создаваемого файла не может быть пустым.")


if __name__ == '__main__':
    main()
