"""
Лабораторная работа №12 "Текстовый процессор"
Гаев Дмитрий ИУ7-14Б

Назначение программы: текстовый процессор с меню, который будет позволять выполнять следующие действия:
                      1. Выровнять текст по левому краю.
                      2. Выровнять текст по правому краю.
                      3. Выровнять текст по ширине.
                      4. Удаление всех вхождений заданного слова.
                      5. Замена одного слова другим во всём тексте.
                      6. Вычисление арифметических выражений над целыми числами внутри текста (сложение и умножение).
                      7. Найти (вывести на экран) и затем удалить предложение с самым коротким словом.
"""

from math import inf

# Блок 1: определение функций


def correct_action_input(prompt):
    try:
        num = int(input(prompt))  # значение, введенное пользователем
        while num < 0 or num > 7:
            print('Ошибка ввода! Команда для текстового процессора это число от 0 до 7.')
            return correct_action_input(prompt)
    except ValueError:
        print('Ошибка ввода! Команда для текстового процессора это число от 0 до 7.')
        return correct_action_input(prompt)
    return num


def left_alignment(txt, ln):
    for ind in range(ln):
        txt[ind] = ' '.join(txt[ind].split())  # выравнивание по левой стороне
    return txt


def right_alignment(txt, ln):
    lengths = []  # список длин строк
    for ind in range(ln):
        txt[ind] = ' '.join(txt[ind].split())
        lengths.append(len(txt[ind]))  # сохранение длин
    max_length = max(lengths)  # максимальная длина строки
    for ind in range(ln):
        txt[ind] = ' ' * (max_length - lengths[ind]) + txt[ind]  # выравнивание по правой стороне
    return txt


def justify_alignment(txt, ln):
    lengths = []  # список длин строк
    spaces = []  # список количества пробелов в строках
    for ind in range(ln):
        txt[ind] = ' '.join(txt[ind].split())
        lengths.append(len(txt[ind]))  # сохранение длин
        spaces.append(txt[ind].count(' '))  # сохранение количества пробелов
    max_length = max(lengths)  # максимальная длина строки
    for ind in range(ln):
        if spaces[ind] != 0:
            extra_spaces = (max_length - lengths[ind]) % spaces[ind]  # "лишние" пробелы
            spaces_to_add = (max_length - lengths[ind]) // spaces[ind]  # сколько пробелов надо добавить
            line = txt[ind].split()  # разбиение строки на список слов
            if extra_spaces != 0:  # если пробелы не одинаковой длины
                part_1 = (' ' * (spaces_to_add + 2)).join(line[:extra_spaces + 1])  # часть с добавленными "лишними"
                # пробелами
                part_2 = (' ' * (spaces_to_add + 1)).join(line[extra_spaces + 1:])  # часть без добавленных "лишних"
                # пробелов
                txt[ind] = part_1 + (' ' * (spaces_to_add + 1)) + part_2  # склеиваем две части в строку,
                # выравненную по ширине
            else:  # если пробелы одинаковой длины
                txt[ind] = (' ' * (spaces_to_add + 1)).join(line)  # выравнивание по ширине
    return txt


def delete_word(txt, word, ln):
    for ind in range(ln):
        new_line = (' ' + txt[ind] + ' ').replace(f' {word} ', ' ').replace(f' {word},', ',')\
            .replace(f' {word}.', '.').strip()
        # удаление слова
        txt[ind] = new_line  # перезаписывание строки
    return txt


def replace_word(txt, word_1, word_2, ln):
    for ind in range(ln):
        new_line = (' ' + txt[ind] + ' ').replace(f' {word_1} ', f' {word_2} ')\
            .replace(f' {word_1},', f' {word_2},') \
            .replace(f' {word_1}.', f' {word_2}.').strip()  # замена слова
        txt[ind] = new_line  # перезаписывание строки
    return txt


def multiplication(line, line_ind):
    left = line_ind - 1
    right = line_ind + 1
    while line[left] == ' ':
        left -= 1
    while line[right] == ' ':
        right += 1
    if left >= 0 and right < len(line) and line[left] in '0123456789' and line[right] in '0123456789':
        while left >= 0 and right < len(line) and line[left] in '0123456789' or line[right] in '0123456789':
            if left > 0 and line[left] in '0123456789':
                left -= 1
            if right < len(line) - 1 and line[right] in '0123456789':
                right += 1
        new_line = line[:left + 1] + str(int(line[left + 1:line_ind]) * int(line[line_ind + 1:right])) + line[
                                                                                                         right:]
        return new_line, len(new_line), len(line)
    else:
        return line, len(line), len(line)


def addiction(line, line_ind):
    left = line_ind - 1
    right = line_ind + 1
    while line[left] == ' ':
        left -= 1
    while line[right] == ' ':
        right += 1
    if left >= 0 and right < len(line) and line[left] in '0123456789' and line[right] in '0123456789':
        while left >= 0 and right <= len(line) - 1 and (line[left] in '0123456789' or line[right] in '0123456789'):
            if left > 0 and line[left] in '0123456789':
                left -= 1
            if right < len(line) - 1 and line[right] in '0123456789':
                right += 1
        new_line = line[:left + 1] + str(round(int(line[left + 1:line_ind]) + int(line[line_ind + 1:right]), 2)) + \
                   line[right:]
        return new_line, len(new_line), len(line)
    else:
        return line, len(line), len(line)


def addiction_and_multiplication(txt):
    for ind in range(len(txt)):
        line = txt[ind]
        line = ' ' + line + ' '
        line_ind = 0
        while line_ind < len(line):
            if line[line_ind] == '*':
                line, new_line_len, line_len = multiplication(line, line_ind)
                line_ind -= (line_len - new_line_len)
            line_ind += 1
        line_ind = 0
        while line_ind < len(line):
            if line[line_ind] == '+':
                line, new_line_len, line_len = addiction(line, line_ind)
                line_ind -= (line_len - new_line_len)
            line_ind += 1
        txt[ind] = line.strip()
    return txt


def find_and_delete(txt, ln):
    sentences = []  # список предложений
    sentence = ''  # предложение
    for ind in range(ln):  # перебор строк
        if ind != 0:  # при каждой смене строки (кроме первого) добавляем в предложение символ переноса строки
            sentence += '\n'
        for symbol in txt[ind]:  # перебор символов в строке
            if symbol == '.':
                sentences.append(sentence.strip() + '.')  # если находим точку добавляем предложение в список
                sentence = ''  # обновляем предложение для составления новых
            else:
                sentence += symbol  # записываем символы в текущее предложение
    min_length = inf  # минимальная длина слова
    required_sentence = ''  # предложение с самым коротким словом
    for sent in sentences:  # перебор предложений
        for word in sent.split():  # перебор слов
            cur_length = len(word)  # длина текущего слова
            if cur_length < min_length:
                min_length = cur_length  # обновляем минимум
                required_sentence = sent  # обновляем предложение с самым коротким словом
    separated_sentence = required_sentence.split('\n')  # разделяем предложение по символу переноса строки
    sentence_length = len(separated_sentence)  # количество строк, на которые разнесено найденное предложение
    count = 0  # счетчик строк на которых нашлись части предложения
    cur_ind = 0  # индекс текущей части предложения
    end_index = 0  # индекс строки, где расположилась последняя часть предложения
    for ind in range(ln):  # перебор строк
        if separated_sentence[cur_ind] in txt[ind]:  # проверка на то что часть предложения есть в строке
            count += 1  # обновление счетчик
            cur_ind += 1  # обновление текущий индекс
        else:
            count = 0  # обнуление счетчика
            cur_ind = 0  # обнуление текущего индекса
        if count == sentence_length:  # предложение целиком оказалось на ближайших строках
            end_index = ind  # сохраняем индекс последней строки
            break
    cur_ind = 0  # обнуление индекса текущей части предложения для использования его при удалении предложения
    for i in range(end_index - sentence_length + 1, end_index + 1):  # перебор строк, где расположено предложение
        txt[i] = txt[i].replace(separated_sentence[cur_ind], '').strip()  # удаление частей предложения из строк
        cur_ind += 1  # обновление текущий индекс
    required_sentence = required_sentence.replace('\n', ' ')  # форматирование предложения для вывода
    print('Предложение с самым коротким словом: ')
    print('\033[3m\033[34m{}\033[0m'.format(' '.join(required_sentence.split())))  # вывод предложения
    return txt


def main():

    # Блок 2: заданный текст

    text = ['    снег снеговик На столе 1 + лежала  2 +   3*5',
            'книга.   Она была',
            'открыта. Страницы',
            'перелистывались.       Свет 6   +1*8 от лампы мягко освещал',
            'текст. В комнате стояла',
            'тишина. Каждый',
            'был погружен в свои',
            'мысли. Время',
            'текло',
            'незаметно. 1+      2.']
    length = len(text)  # количество строк в тексте

    # Блок 3: реализация работы текстового процессора

    while True:
        print()
        print('Команды текстового процессора:\n0. Завершить работу процессора.\n1. Выровнять текст по левому краю.\n'
              '2. Выровнять текст по правому краю.\n3. Выровнять текст по ширине.\n4. Удалить слово из текста.\n'
              '5. Заменить слово в тексте на другое.\n6. Вычисление сумм и произведений в тексте.\n7. Вывести на экран '
              'и удалить из текста предложение с самым коротким словом.')
        action = correct_action_input('Введите номер команды для исполнения: ')
        if action == 0:  # прекращение работы процессора
            break
        elif action == 1:  # равнение строк по левому краю
            text = left_alignment(text, length)
        elif action == 2:  # равнение строк по правому краю
            text = right_alignment(text, length)
        elif action == 3:  # равнение строк по ширине
            text = justify_alignment(text, length)
        elif action == 4:  # удаление слова из текста
            word_for_delete = input('Введите удаляемое слово: ')  # ввод слова для удаления
            text = delete_word(text, word_for_delete, length)
        elif action == 5:  # замена слова в тексте
            word_for_replace = input('Введите заменяемое слово: ')  # ввод заменяемого слова
            replacing_word = input('Введите заменяющее слово: ')  # ввод заменяющего слова
            text = replace_word(text, word_for_replace, replacing_word, length)
        elif action == 6:  # вычисление сумм и произведений в тексте
            text = addiction_and_multiplication(text)
        else:  # найти и удалить предложение в тексте
            text = find_and_delete(text, length)
        print()
        print('Текст:')
        for text_line in text:
            print('\033[3m\033[34m{}\033[0m'.format(text_line))  # вывод текста


if __name__ == '__main__':
    main()
