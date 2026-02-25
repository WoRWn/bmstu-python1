"""
Лабораторная работа №13 "База данных в текстовом файле"
Гаев Дмитрий ИУ7-14Б

Назначение программы: работа с базой данных в текстовом файле с помощью меню посредством выполнения следующих действий:
                    1. Выбрать файл для работы
                    2. Инициализировать базу данных (создать либо перезаписать файл и заполнить
                    его записями)
                    3. Вывести содержимое базы данных
                    4. Добавить запись в конец базы данных
                    5. Поиск по одному полю
                    6. Поиск по двум полям

"""


def correct_action_input(prompt):
    num = 0  # номер команды
    while num < 1 or num > 7:
        try:
            num = int(input(prompt))  # ввод номера команды
            if num < 1 or num > 7:
                print('Ошибка ввода! Команда это число от 1 до 7.')
        except ValueError:
            print('Ошибка ввода! Команда это число от 1 до 7.')
    return num


def file_exists(name):
    try:
        open(name, "r", encoding="UTF-8")  # пробуем открыть файл
        return True, ""
    except FileNotFoundError:
        error = "Ошибка! Файл не найден."
        return False, error


def correct_line(line):
    subjects = ["математический анализ", "аналитическая геометрия", "инженерная графика", "программирование", "линукс",
                "английский язык", "теоретическая информатика", "история"]  # список предметов
    results = ["отлично", "хорошо", 'удовлетворительно', "неудовлетворительно"]  # список результатов
    fields = line.split('|')  # список полей строки БД
    if len(fields) == 4:  # проверка на соответствие количеству столбцов БД
        if fields[0].strip()[:-1] == "РК" and fields[0][2] in "123456789":  # проверка 1 поля
            if fields[1].strip().lower() in subjects:  # проверка 2 поля
                try:
                    float(fields[2].strip())  # проверка 3 поля
                    if fields[3].strip() in results:  # проверка 4 поля
                        return True, ""
                    else:
                        error = 'Неверно введено поле "Результат"'  # текст ошибки
                        return False, error
                except ValueError:
                    error = 'Неверно введено поле "Балл"'  # текст ошибки
                    return False, error
            else:
                error = 'Неверно введено поле "Предмет"'  # текст ошибки
                return False, error
        else:
            error = 'Неверно введено поле "Номер РК"'  # текст ошибки
            return False, error
    else:
        error = 'Ошибка! Длина записи - 4 поля.'  # текст ошибки
        return False, error


def database_initialization(name):
    try:
        file = open(name, "w+", encoding="UTF-8")  # пробуем открыть файл
        line = " "
        print("Формат записи: Номер РК | Предмет | Балл | Результат")  # формат записи строки
        while line != "":
            line = input('Введите новую строку базы данных: ')  # ввод новой строки
            if line == "":
                file.write(line)  # добавляем строку
                return True, ""
            else:
                flag = correct_line(line)[0]  # результат проверки строки на корректность
                error = correct_line(line)[1]  # ошибка при проверке строки
                if flag:
                    file.seek(0, 2)  # ставим курсор в конец файла
                    file.write(line + '\n')  # добавляем строку с переносом
                    return True, ""
                else:
                    return False, error
        file.close()  # закрываем файл
    except FileNotFoundError:
        error = "Ошибка! Название создаваемого файла не может быть пустым."  # текст ошибки
        return False, error


def print_database(name):
    file = open(name, "r", encoding="UTF-8")  # открываем файл
    print()
    for line in file:
        fields = line.strip().split('|')  # разделяем строку на поля
        formatted_line = '{:>5}|{:>25}|{:>5}|{:>21}'.format(*fields)  # отформатированная строка
        print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
    print()
    file.close()  # закрываем файл


def add_to_database(name):
    file = open(name, "a+", encoding="UTF-8")  # открываем файл для записи в конец
    print("Формат записи: Номер РК | Предмет | Балл | Результат")  # формат записи строки
    line = input('Введите новую строку базы данных: ')  # ввод новой строки
    flag = correct_line(line)[0]  # результат проверки строки на корректность
    error = correct_line(line)[1]  # ошибка при проверке строки
    if flag:
        file.seek(0, 2)    # ставим курсор в конец файла
        file.write(line + '\n')  # добавляем строку с переносом
    else:
        print(error)
    file.close()  # закрываем файл


def field_search(name):
    file = open(name, "r", encoding="UTF-8")  # открываем файл для чтения
    search_field = input("Введите поле для поиска: ")  # поле для поиска
    flag = False  # найдено ли поле
    for line in file:
        for field in line.split('|'):
            if search_field == field.strip():  # перебираем поля
                fields = line.strip().split('|')  # разделяем строку на поля
                formatted_line = '{:>5}|{:>25}|{:>5}|{:>21}'.format(*fields)  # отформатированная строка
                print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
                flag = True
                break
    if not flag:  # проверка на наличие данных
        print('Заданные данные отсутствуют')
    file.close()


def two_fields_search(name):
    file = open(name, "r", encoding="UTF-8")  # открываем файл для чтения
    search_field_1 = input("Введите первое поле для поиска: ")  # первое поле для поиска
    search_field_2 = input("Введите второе поле для поиска: ")  # второе поле для поиска
    flag = False  # флаг, показывающий присутствие введенного поля в таблице
    for line in file:
        flag_1 = False  # найдено ли первое поле
        flag_2 = False  # найдено ли второе поле
        for field in line.split('|'):
            if search_field_1 == field.strip() and not flag_1:  # найдено первое поле
                flag_1 = True
            elif search_field_2 == field.strip():  # найдено первое поле
                flag_2 = True
            if flag_1 and flag_2:  # найдено оба поля
                fields = line.strip().split('|')
                formatted_line = '{:>5}|{:>25}|{:>5}|{:>21}'.format(*fields)  # отформатированная строка
                print('\033[3m\033[34m{}\033[0m'.format(formatted_line))  # вывод отформатированной строки
                flag = True
                break
    if not flag:  # проверка на наличие данных
        print('Заданные данные отсутствуют')
    file.close()


def main():
    name = ""  # имя файла
    flag = False  # задан ли файл
    while True:
        print('Команды:\n1. Выбрать файл для работы\n2. Инициализировать базу данных\n3. Вывести содержимое базы данных'
              '\n4. Добавить запись в конец базы данных\n5. Поиск по одному полю\n6. Поиск по двум полям\n7. '
              'Завершение работы')  # вывод меню
        action = correct_action_input('Введите номер команды для исполнения: ')  # выбор действия
        if action == 1:
            name = input('Введите имя файла: ')  # ввод имени файла
        elif action == 2:
            flag = database_initialization(name)[0]  # результат проверки строки на корректность
            error = database_initialization(name)[1]  # ошибка при проверке строки
            if not flag:
                print(error)  # вывод ошибки
        elif action == 7:
            break
        if not flag:
            flag, error = file_exists(name)  # результат проверки строки на корректность и ошибка при проверке строки
            if not flag:
                print(error)  # вывод ошибки
        else:
            if action == 3:
                print_database(name)
            elif action == 4:
                add_to_database(name)
            elif action == 5:
                field_search(name)
            elif action == 6:
                two_fields_search(name)


if __name__ == '__main__':
    main()
