from struct import *
import os

data_list = [1, 2, 3, 4, 5, 6, 8, 12, 10]

with open("nums.bin", "w+b") as file:
    data = pack("{:}i".format(len(data_list)), *data_list)
    file.write(data)

with open("nums.bin", "r+b") as file:
    num_count = 0
    while True:
        if num_count == len(data_list) // 2 + 1:
            break
        file.seek(-calcsize("i") * (num_count + 1), 2)
        data = file.read(calcsize("i"))
        num_end = data
        file.seek(num_count * calcsize("i"))
        data = file.read(calcsize("i"))
        num_start = data
        file.seek(-calcsize("i"), os.SEEK_CUR)
        file.write(num_end)
        file.seek(-calcsize("i") * (num_count + 1), 2)
        file.write(num_start)
        num_count += 1

with open("nums.bin", "rb") as file:
    while True:
        data = file.read(calcsize("i"))
        if not data:
            break
        line = unpack("i", data)
        print(*line, end=" ")
