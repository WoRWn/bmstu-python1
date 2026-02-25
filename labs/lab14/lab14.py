"""
Лабораторная работа №14 "База данных на бинарном файле"
Гаев Дмитрий ИУ7-14Б

Назначение программы: работа с базой данных на бинарном файле с помощью меню посредством выполнения следующих действий:
                    1. Выбрать файл для работы
                    2. Инициализировать базу данных (создать либо перезаписать файл и заполнить
                    его записями)
                    3. Вывести содержимое базы данных
                    4. Добавить запись в произвольное место базы данных (пользователь указывает
                    номер позиции, в которую должна быть вставлена запись)
                    5. Удалить произвольную запись из базы данных (пользователь указывает номер
                    удаляемой записи)
                    6. Поиск по одному полю
                    7. Поиск по двум полям
"""

from struct import *
import os


def correct_action_input(prompt):
    num = 0  # номер команды
    while num < 1 or num > 8:
        try:
            num = int(input(prompt))  # ввод номера команды
            if num < 1 or num > 8:
                print('Ошибка ввода! Команда это число от 1 до 8.')
        except ValueError:
            print('Ошибка ввода! Команда это число от 1 до 8.')
    return num


def correct_1(line):
    fields = line.split('|')  # список полей строки БД
    if fields[0].strip()[:-1] == "РК" and fields[0][2] in "123456789":
        return True
    else:
        print('Неверно введено поле "Номер РК"')
        return False


def correct_2(line):
    fields = line.split('|')  # список полей строки БД
    subjects = ["математический анализ", "аналитическая геометрия", "инженерная графика", "программирование", "линукс",
                "английский язык", "теоретическая информатика", "история"]  # список предметов
    if fields[1].strip().lower() in subjects:
        return True
    else:
        print('Неверно введено поле "Предмет"')
        return False


def correct_3(line):
    fields = line.split('|')  # список полей строки БД
    try:
        float(fields[2].strip())
        return True
    except ValueError:
        print('Неверно введено поле "Балл"')
        return False


def correct_result(line):
    fields = line.split('|')  # список полей строки БД
    results = ["отлично", "хорошо", 'удовлетворительно', "неудовлетворительно"]  # список результатов
    if fields[3].strip().lower() in results:  # проверка 4 поля
        return True
    else:
        print('Неверно введено поле "Результат"')
        return False


def correct_line(line):
    fields = line.split('|')
    if len(fields) == 4:
        if correct_1(line) and correct_2(line) and correct_3(line) and correct_result(line):
            return True
    else:
        print('Ошибка! Длина записи - 4 поля.')
        return False


def database_initialization(name, db_fmt):
    try:
        with open(name, "w+b") as file:
            line = " "  # новая строка
            print("Формат записи: Номер РК | Предмет | Балл | Результат")  # формат записи строки
            while line != "":
                line = input('Введите новую строку базы данных: ')  # ввод новой строки
                if line != "":  # пока строка не пустая
                    if correct_line(line):
                        line = line.split('|')  # разделяем строку на поля
                        line0 = bytes(line[0].strip(), encoding='windows-1251')  # первое поле
                        line1 = bytes(line[1].strip(), encoding='windows-1251')  # второе поле
                        line3 = bytes(line[3].strip(), encoding='windows-1251')  # четвертое поле
                        file.write(pack(db_fmt, line0, line1, float(line[2]), line3, b'\n'))  # запись строки в файл
    except FileNotFoundError:
        print("Ошибка! Название создаваемого файла не может быть пустым.")


def print_database(db_fmt, line_size, name):
    try:
        with open(name, "r+b") as file:
            while True:
                data = file.read(line_size)  # считываем строку БД
                if not data:  # пока строки не пустые
                    break
                line = list(unpack(db_fmt, data))  # распаковываем строку
                line0 = line[0].decode('windows-1251').replace('\x00', '')  # первое поле
                line1 = line[1].decode('windows-1251').replace('\x00', '')  # второе поле
                line2 = '{:.2g}'.format(line[2])  # третье поле
                line3 = line[3].decode('windows-1251').replace('\x00', '')  # четвертое поле
                line = [line0, line1, line2, line3]  # собираем строку
                formatted_line = '{:>3} | {:>23} | {:>3} | {:>19}'.format(*line)  # отформатированная строка
                print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
    except FileNotFoundError:
        print("Файл не был найден.")


def add_to_database(name, db_fmt, line_size):
    try:
        with open(name, "r+b") as file:
            print("Формат записи: Номер РК | Предмет | Балл | Результат")  # формат записи строки
            line = input('Введите новую строку базы данных: ')  # ввод новой строки
            line_num = int(input('Введите индекс, на которую будет добавлена строка (если он превысит количество '
                                 'строк в файле, то строка добавится в конец): '))  # индекс строки
            while line_num < 0:  # проверка на индекс строки
                print("Ошибка! Индекс строки - число >= 0.")
                line_num = int(input('Введите индекс, на которую будет добавлена строка (если он превысит количество '
                                     'строк в файле, то строка добавится в конец): '))  # индекс строки
            if correct_line(line):  # проверка на то, что строка введена правильно
                line_fields = line.split("|")  # разделяем строку по полям
                line0 = bytes(line_fields[0], encoding='windows-1251')  # первое поле
                line1 = bytes(line_fields[1], encoding='windows-1251')  # второе поле
                line3 = bytes(line_fields[3], encoding='windows-1251')  # четвертое поле
                line = pack(db_fmt, line0, line1, float(line_fields[2]), line3, b'\n')  # пакуем строку
                file.read(line_size * line_num)  # переходим к нужной строке в файле
                while True:
                    data = file.read(line_size)  # считываем строку
                    if not data:  # пока строки не пустые
                        break
                    file.seek(-line_size, os.SEEK_CUR)  # возвращаемся к месту записи строки
                    file.write(line)  # записываем строку
                    line = data  # сохраняем следующую строку, чтобы перенести ее
                file.write(line)  # записываем перенесенную строку
    except FileNotFoundError:
        print("Файл не был найден.")


def remove_from_database(name, line_size):
    try:
        with open(name, "r+b") as file:
            line_num = int(input('Введите индекс, по которому будет удалена строка (если он превысит количество '
                                 'строк в файле, то удалится последняя строка): '))  # индекс строки
            while line_num < 0:  # проверка на индекс строки
                print("Ошибка! Индекс строки - число >= 0.")
                line_num = int(input('Введите индекс, по которому будет удалена строка (если он превысит количество '
                                     'строк в файле, то удалится последняя строка): '))  # индекс строки
            file.read(line_size * line_num)  # переходим к нужной строке в файле
            while True:
                data = file.read(line_size)  # считываем строку
                next_line = file.read(line_size)  # считываем следующую строку, чтобы перенести ее
                if not next_line or not data:  # пока строки не пустые
                    break
                file.seek(-2 * line_size, os.SEEK_CUR)  # возвращаемся к месту записи следующей строки
                file.write(next_line)  # записываем следующую строку
            file.seek(-line_size, os.SEEK_END)  # возвращаемся к месту удаления строки
            file.truncate()  # удаление строки
    except FileNotFoundError:
        print("Файл не был найден.")


def field_search(name, db_fmt, line_size):
    try:
        with open(name, "r+b") as file:  # открываем файл для чтения
            print('Поиск осуществляется по столбцу "Номер РК"')
            search_field = input("Введите поле для поиска: ")  # поле для поиска
            while True:
                data = file.read(line_size)  # считываем строку
                if not data:  # пока строки не пустые
                    print('Заданные данные отсутствуют')
                    break
                line = list(unpack(db_fmt, data))  # распаковываем строку
                line0 = line[0].decode('windows-1251').replace('\x00', '')  # первое поле
                line1 = line[1].decode('windows-1251').replace('\x00', '')  # второе поле
                line2 = '{:.2g}'.format(line[2])  # третье поле
                line3 = line[3].decode('windows-1251').replace('\x00', '')  # четвертое поле
                line = [line0, line1, line2, line3]  # собираем строку
                formatted_line = '{:>3} | {:>23} | {:>3} | {:>19}'.format(*line)  # отформатированная строка
                if search_field == line0:  # найдено совпадение
                    print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
    except FileNotFoundError:
        print("Файл не был найден.")


def two_fields_search(name, db_fmt, line_size):
    try:
        with open(name, "r+b") as file:  # открываем файл для чтения
            print('Поиск осуществляется по столбцам "Номер РК" и "Результат"')
            search_field_1 = input("Введите первое поле для поиска: ")  # первое поле для поиска
            search_field_2 = input("Введите второе поле для поиска: ")  # второе поле для поиска
            while True:
                data = file.read(line_size)  # считываем строку
                if not data:  # пока строки не пустые
                    print('Заданные данные отсутствуют')
                    break
                line = list(unpack(db_fmt, data))  # распаковываем строку
                line0 = line[0].decode('windows-1251').replace('\x00', '')  # первое поле
                line1 = line[1].decode('windows-1251').replace('\x00', '')  # второе поле
                line2 = '{:.2g}'.format(line[2])  # третье поле
                line3 = line[3].decode('windows-1251').replace('\x00', '')  # четвертое поле
                line = [line0, line1, line2, line3]  # собираем строку
                formatted_line = '{:>3} | {:>23} | {:>3} | {:>19}'.format(*line)  # отформатированная строка
                if search_field_1 == line0 and search_field_2 == line3 or \
                        search_field_1 == line3 and search_field_2 == line0:  # найдено совпадение
                    print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
    except FileNotFoundError:
        print("Файл не был найден.")


def main():
    db_fmt = "3s23sf19s2s"  # формат строк в БД
    line_size = calcsize(db_fmt)  # количество байт, занимаемое строкой
    name = ""  # имя файла
    while True:
        print('Команды:\n1. Выбрать файл для работы\n2. Инициализировать БД\n3. Вывести содержимое БД\n4. Добавить '
              'запись в произвольное место БД\n5. Удалить произвольную запись из БД\n6. Поиск по одному полю\n7. Поиск '
              'по двум полям\n8. Завершение работы')  # вывод меню
        action = correct_action_input('Введите номер команды для исполнения: ')  # выбор действия
        if action == 1:
            name = input('Введите имя файла: ')  # ввод имени файла
        elif action == 2:
            database_initialization(name, db_fmt)  # инициализация БД
        elif action == 3:
            print_database(db_fmt, line_size, name)  # вывод БД
        elif action == 4:
            add_to_database(name, db_fmt, line_size)  # добавление строки в определенное место БД
        elif action == 5:
            remove_from_database(name, line_size)  # удаление строки по индексу в БД
        elif action == 6:
            field_search(name, db_fmt, line_size)  # поиск по полю в БД
        elif action == 7:
            two_fields_search(name, db_fmt, line_size)  # поиск по двум полям в БД
        else:
            break  # выход


if __name__ == "__main__":
    main()

# Файл - поименованная область данных, хранимая во вторичной памяти (возможно даже целая)
