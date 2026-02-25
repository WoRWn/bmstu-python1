# Функция высшего порядка - функция принимающая в качестве аргумента или возвращающая другие функции
# Позиционные параметры - параметры, которые передаются в функцию с соблюдением их позиции

with open("in.txt", "r") as in_file, open("out.txt", "w") as out_file:
    buffer = ""
    while True:
        symbol = in_file.read(1)
        if not symbol:
            break
        if symbol == "." and buffer:
            buffer += "."
            out_file.write(buffer.strip() + "\n")
            buffer = ""
        else:
            buffer += symbol
