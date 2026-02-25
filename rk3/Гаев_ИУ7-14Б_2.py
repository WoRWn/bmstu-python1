from struct import *
import os
from math import inf

data_list = [[2, 0.00001],
             [3, 0.00001],
             [5, 0.00001],
             [6, 0.00001]]


def f(x):
    return x**3 + 17*x + 6


def trapezoid_method(start, end, count):
    step = (end - start) / count
    x = start
    result = 0
    while x + step <= end:
        result += (f(x) + f(x + step)) / 2
        x += step
    return result * step


def integral_with_epsilon(start, end, eps):
    n = 1
    while abs(trapezoid_method(start, end, n) - trapezoid_method(start, end, 2*n)) >= eps:
        n *= 2
    return n, trapezoid_method(start, end, n)


with open("in.bin", "wb") as file:
    curr_index = 0
    for i in range(len(data_list)):
        data = pack("hf", data_list[curr_index][0], data_list[curr_index][1])
        file.write(data)
        curr_index += 1

with open("in.bin", "r+b") as file:
    max_integral = -inf
    max_integral_ind = 0
    curr_index = 0
    while True:
        data = file.read(calcsize("hf"))
        if not data:
            break
        line = unpack("hf", data)
        count, integral = integral_with_epsilon(0, line[0], line[1])
        data = pack("hf", count, integral)
        file.seek(-calcsize("hf"), os.SEEK_CUR)
        file.write(data)
        if integral > max_integral:
            max_integral = integral
            max_integral_ind = curr_index
        curr_index += 1
    file.seek((curr_index + 1) * calcsize("hf"))
    while True:
        data = file.read(calcsize("hf"))
        if not data:
            break
        file.seek(-calcsize("hf"), os.SEEK_CUR)
        file.write(data)
    file.seek(-calcsize("hf"), 2)
    file.truncate()

with open("in.bin", "r+b") as file:
    while True:
        data = file.read(calcsize("hf"))
        if not data:
            break
        line = unpack("hf", data)
        print(*line)
