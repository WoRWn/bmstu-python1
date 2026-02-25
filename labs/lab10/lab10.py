"""
Лабораторная работа №10 "Вычисление приближенного значения интеграла"
Гаев Дмитрий ИУ7-14Б

Назначение программы: 1) посчитать численные значения интегралов методам правых прямоугольников и методом трапеций для
                         двух количеств отрезков разбиения
                      2) вывести таблицу значений
                      3) для каждого полученного значения интеграла вычислить абсолютную и относительную погрешности
                         относительно настоящего значения интеграла и вывести их
                      4) определить более точный метод
                      5) для менее точного метода итерационно определить количество участков разбиения, для которого
                         интеграл будет вычислен с заданной точностью на основе формулы: |I(N) - I(2N)| < ε
"""


def main():

    # Блок 1: определение функций

    from utils import function, primitive, right_rectangles_method, trapezoid_method

    def correct_segments_input(prompt: str) -> int:
        """
        Проверка правильности ввода количества отрезков разбиения

        :param prompt: Приглашение к вводу
        :return: Значение, введенное пользователем
        """
        try:
            num = int(input(prompt))  # значение, введенное пользователем
            while num < 1:
                print('Ошибка ввода! Количество отрезков разбиения - целое положительное число')
                return correct_segments_input(prompt)
            return num
        except ValueError:
            print('Ошибка ввода! Количество отрезков разбиения - целое положительное число')
            return correct_segments_input(prompt)

    def correct_start_stop_input(prompt: str) -> float:
        """
        Проверка правильности ввода значений начала и конца отрезка

        :param prompt: Приглашение к вводу
        :return: Значение, введенное пользователем
        """
        try:
            num = float(input(prompt))  # значение, введенное пользователем
            return num
        except ValueError:
            print('Ошибка ввода! Начало и конец отрезка это число')
            return correct_start_stop_input(prompt)

    def formatted_table(segs_1: int, segs_2: int, integ_1: float, integ_2: float, integ_3: float, integ_4: float) \
            -> list:
        """
        Таблица значений интегралов в зависимости от метода интегрирования и количества отрезков разбиения

        :param segs_1: Первое количество отрезков разбиения
        :param segs_2: Второе количество отрезков разбиения
        :param integ_1: Значение интеграла методом правых прямоугольников для первого количества отрезков разбиения
        :param integ_2: Значение интеграла методом трапеций для первого количества отрезков разбиения
        :param integ_3: Значение интеграла методом правых прямоугольников для второго количества отрезков разбиения
        :param integ_4: Значение интеграла методом трапеций для второго количества отрезков разбиения
        :return: Отформатированная таблица
        """
        table = []  # таблица
        table += ['-' * 64]
        table += ['|' + ' ' * 30 + '| {:13d} '.format(segs_1) + '| {:13d} |'.format(segs_2)]
        table += ['|' + '-' * 62 + '|']
        table += ['|' + ' Метод правых прямоугольников ' + '| {:13.6f} '.format(integ_1) + '| {:13.6f} |'
                  .format(integ_3)]
        table += ['|' + '-' * 62 + '|']
        table += ['|' + ' Метод трапеций ' + ' ' * 14 + '| {:13.6f} '.format(integ_2) + '| {:13.6f} |'.format(integ_4)]
        table += ['-' * 64]
        return table

    def absolute_and_relative_error(integ: float, true_integ: float) -> [float, float]:
        """
        Вычисление абсолютной и относительной погрешности для интеграла, вычисленного определенным методом, относительно
        настоящего значения интеграла

        :param integ: Интеграл, вычисленный определенным методом
        :param true_integ: Настоящий интеграл
        :return: Пара значений - абсолютной и относительной погрешности
        """
        absolute_err = true_integ - integ  # абсолютная погрешность
        relative_err = absolute_err / integ * 100  # относительная погрешность в %
        return abs(absolute_err), abs(relative_err)

    def accuracy_for_method(method: function, start: float, stop: float, eps: float, max_segs: int) -> int:
        """
        Определение количества отрезков для достижения требуемой точности заданного метода по формуле:
        |I(N) - I(2N)| < ε

        :param method: Метод, для которого надо определить количество отрезкой разбиения
        :param start: Начало отрезка интегрирования
        :param stop: Конец отрезка интегрирования
        :param eps: Заданная пользователем точность
        :param max_segs: Предел количества участков разбиения при итерационном поиске
        :return: Количество отрезков разбиения
        """
        segments = 1  # количество отрезков разбиения
        while abs(method(start, stop, segments, eps) - method(start, stop, 2 * segments, eps)) > eps:
            segments += 1
            # print(abs(method(start, stop, segments) - method(start, stop, 2 * segments)))
            if segments > max_segs:
                break
        return segments

    # Блок 2: ввод значений количества участков разбиения, начала и конца отрезка интегрирования, задание точности
    segments_1 = correct_segments_input('Введите первое количество участков разбиения: ')
    segments_2 = correct_segments_input('Введите второе количество участков разбиения: ')
    x1 = correct_start_stop_input('Введите начало отрезка интегрирования: ')
    x2 = correct_start_stop_input('Введите конец отрезка интегрирования: ')
    epsilon = 1e-3  # значение точности (можно менять на усмотрение пользователя)
    max_segments = 10000  # предел итерационного поиска количества участков разбиения (можно менять на усмотрение
    # пользователя)
    method_1 = right_rectangles_method  # первый метод интегрирования
    method_2 = trapezoid_method  # второй метод интегрирования

    # Блок 3: вычисление интегралов
    integral = primitive(x2) - primitive(x1)  # вычисление значения настоящего интеграла
    integral_1 = method_1(x1, x2, segments_1, epsilon)  # интеграл методом правых прямоугольников для
    # первого количества участков разбиения
    integral_2 = method_2(x1, x2, segments_1, epsilon)  # интеграл методом трапеций для первого количества
    # участков разбиения
    integral_3 = method_1(x1, x2, segments_2, epsilon)  # интеграл методом правых прямоугольников для
    # второго количества участков разбиения
    integral_4 = method_2(x1, x2, segments_2, epsilon)  # интеграл методом трапеций для второго количества
    # участков разбиения

    # Блок 4: вычисление абсолютных и относительных погрешностей для каждого интеграла относительно настоящего
    integral_1_errors = absolute_and_relative_error(integral_1, integral)
    integral_2_errors = absolute_and_relative_error(integral_2, integral)
    integral_3_errors = absolute_and_relative_error(integral_3, integral)
    integral_4_errors = absolute_and_relative_error(integral_4, integral)

    # Блок 5: вывод таблицы, настоящего значения интеграла, абсолютных и относительных погрешностей
    print()
    for line in formatted_table(segments_1, segments_2, integral_1, integral_2, integral_3, integral_4):
        print(line)
    print('Настоящее значение интеграла: {:.6g}'.format(integral))
    print()
    print('Погрешности для метода правых прямоугольников с разбиением {:}:'.format(segments_1))
    print('Абсолютная: {:.6}, Относительная: {:.6} %'.format(*integral_1_errors))
    print()
    print('Погрешности для метода правых прямоугольников с разбиением {:}:'.format(segments_2))
    print('Абсолютная: {:.6}, Относительная: {:.6} %'.format(*integral_3_errors))
    print()
    print('Погрешности для метода трапеций с разбиением {:}:'.format(segments_1))
    print('Абсолютная: {:.6}, Относительная: {:.6} %'.format(*integral_2_errors))
    print()
    print('Погрешности для метода трапеций с разбиением {:}:'.format(segments_2))
    print('Абсолютная: {:.6}, Относительная: {:.6} %'.format(*integral_4_errors))
    print()

    # Блок 6: определение более точного метода, вычисление нужного количества отрезков разбиения для достижения
    # заданной точности для менее точного метода
    best_errors = min(integral_1_errors[1], integral_2_errors[1], integral_3_errors[1], integral_4_errors[1])
    if integral_1_errors[1] == best_errors or integral_3_errors[1] == best_errors:
        print('Для заданных значений метод правых прямоугольников точнее')
        needed_segments = accuracy_for_method(method_2, x1, x2, epsilon, max_segments)
        new_integral = method_2(x1, x2, needed_segments, epsilon)
    else:
        print('Для заданных значений метод трапеций точнее')
        needed_segments = accuracy_for_method(method_1, x1, x2, epsilon, max_segments)
        new_integral = method_1(x1, x2, needed_segments, epsilon)
    if needed_segments > max_segments:
        print('Не удалось достичь точности вычисления {:.6g} для менее точного метода\n'
              'Количество отрезков разбиения уперлось в предел {:}, заданный пользователем'
              .format(epsilon, max_segments))
        print('Приближенное значение интеграла для менее точного метода: {:.6g}'.format(new_integral))
    else:
        print('Приближенное значение интеграла для менее точного метода с точностью вычисления {:.6g}: {:.6g}'
              .format(epsilon, new_integral))
        print('Количество отрезков разбиения: {:}'.format(needed_segments))


if __name__ == "__main__":
    main()
