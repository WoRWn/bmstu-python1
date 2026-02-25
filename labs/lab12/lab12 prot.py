# Защита лабораторной работы №12
# Гаев Дмитрий ИУ7-14Б

# Задание: добавить возможность использования скобок в функцию вычисления операций сложения и умножения


def multiplication(line, line_ind):
    left = line_ind - 1
    right = line_ind + 1
    while left > 0 and line[left] == ' ':
        left -= 1
    while right < len(line) and line[right] == ' ':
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
    while left > 0 and line[left] == ' ':
        left -= 1
    while right < len(line) and line[right] == ' ':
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


def calculations(line):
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
    return line.strip()


def brackets_calculations(line):
    if '(' in line and ')' in line:
        left = 0
        while line[left] != '(':
            left += 1
        right = len(line) - 1
        while line[right] != ')':
            right -= 1
        new_line = brackets_calculations(line[left + 1:right])
        return (line[:left + 1] + new_line + line[right:]).replace('(', '').replace(')', '')
    else:
        return calculations(line)


def addiction_and_multiplication(txt):
    for ind in range(len(txt)):
        line = txt[ind]
        line = brackets_calculations(line)
        line = calculations(line)
        txt[ind] = line
    return txt



text = ['jfsk  3 + 5 slf',
        'jdkjskf 4 * (( 9 + 6 )  * 2)',
        'skskdk (6 + 4 ) * 4 +   1']

# text = ['    снег снеговик На столе 1 + лежала  2 +   3*5',
#             'книга.   Она была',
#             'открыта. Страницы',
#             'перелистывались.       Свет 6   +1*8 от лампы мягко освещал',
#             'текст. В комнате стояла',
#             'тишина. Каждый',
#             'был погружен в свои',
#             'мысли. Время',
#             'текло',
#             'незаметно. 1+      2.']

text = addiction_and_multiplication(text)
for text_line in text:
    print('\033[3m\033[34m{}\033[0m'.format(text_line))  # вывод текста

# не работает если внутри скобки сложение и снаружи к этой скобке сложение
# не работает если (.....) (.....)
# вроде бы не исключаются слаучаи ( ) пустых скобок
