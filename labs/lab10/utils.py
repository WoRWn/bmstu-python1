from math import sin, cos


def function(x: float) -> float:
    """
    Функция (пользователь меняет на свое усмотрение)

    :param x: Аргумент
    :return: Значение функции в точке x
    """
    return cos(x)


def primitive(x: float) -> float:
    """
    Первообразная заданной функции (пользователь меняет в зависимости от заданной им функции)

    :param x: Аргумент
    :return: Первообразная функции в точке
    """
    return sin(x)


def right_rectangles_method(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом правых прямоугольников

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # высота прямоугольника
    x = start  # аргумент для текущего прямоугольника
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += function(x + h)
        x += h
    result *= h  # умножаем сумму длин всех прямоугольников на общую для них высоту
    return result


def trapezoid_method(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом трапеций

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # высота трапеции
    x = start  # аргумент для текущей трапеции
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += (function(x) + function(x + h)) / 2
        x += h
    result *= h  # умножаем сумму всех средних линий трапеций на общую для них высоту
    return result


def left_rectangles_method(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом левых прямоугольников

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # высота прямоугольника
    x = start  # аргумент для текущего прямоугольника
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += function(x)
        x += h
    result *= h  # умножаем сумму длин всех прямоугольников на общую для них высоту
    return result


def middle_rectangles_method(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом серединных прямоугольников

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # высота прямоугольника
    x = start  # аргумент для текущего прямоугольника
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += function(x + h / 2)
        x += h
    result *= h  # умножаем сумму длин всех прямоугольников на общую для них высоту
    return result


def parabole_method(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом Симпсона (парабол) с делением параболы на 6 прямоугольников

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # ширина параболы
    x = start  # аргумент для текущего прямоугольника
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += function(x) + 4 * function(x + h / 2) + function(x + h)
        x += h
    result *= h / 6  # умножаем сумму длин всех прямоугольников на общую для них высоту
    return result


def simpson_method_3_8(start: float, stop: float, segments: int, eps: float) -> float:
    """
    Вычисление интеграла методом Симпсона 3/8

    :param start: Начало отрезка интегрирования
    :param stop: Конец отрезка интегрирования
    :param segments: Количество отрезков разбиения
    :param eps: Заданная пользователем точность
    :return: Численное значение интеграла
    """
    h = (stop - start) / segments  # ширина параболы
    x = start  # аргумент для текущего прямоугольника
    result = 0  # численное значение интеграла
    while abs(x - stop) > eps:
        result += function(x) + 3 * function(x + h / 3) + 3 * function(x + 2 * h / 3) + function(x + h)
        x += h
    result *= h / 8  # умножаем сумму длин всех прямоугольников на общую для них высоту
    return result
