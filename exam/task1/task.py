from math import inf

with open('in.txt', "r") as in_file:
    matrix = []
    while line := in_file.readline():
        matrix.append([x for x in line.rstrip('\n').split()])

n = len(matrix)
for step in range(n // 2):
    buffer = 0
    if step % 2 == 0:
        for j in range(step, n - step):
            last_buffer = buffer
            matrix[step][j], buffer = last_buffer, matrix[step][j]
        for i in range(step + 1, n - step):
            last_buffer = buffer
            matrix[i][n - step - 1], buffer = last_buffer, matrix[i][n - step - 1]
        for j in range(n - step - 2, step - 1, -1):
            last_buffer = buffer
            matrix[n - step - 1][j], buffer = last_buffer, matrix[n - step - 1][j]
        for i in range(n - step - 2, step - 1, -1):
            last_buffer = buffer
            matrix[i][step], buffer = last_buffer, matrix[i][step]
    else:
        for j in range(n - step - 1, step - 1, -1):
            last_buffer = buffer
            matrix[step][j], buffer = last_buffer, matrix[step][j]
        for i in range(step + 1, n - step):
            last_buffer = buffer
            matrix[i][step], buffer = last_buffer, matrix[i][step]
        for j in range(step + 1, n - step):
            last_buffer = buffer
            matrix[n - step - 1][j], buffer = last_buffer, matrix[n - step - 1][j]
        for i in range(n - step - 2, step - 1, -1):
            last_buffer = buffer
            matrix[i][n - step - 1], buffer = last_buffer, matrix[i][n - step - 1]

with open("out.txt", "w") as out_file:
    for line in matrix:
        out_file.write(' '.join(line) + '\n')

with open("out.txt", "r+") as file:
    result_line = ""
    for i in range(n):
        prev_elem = -inf
        for line in file:
            elem = int(line.rstrip("\n").split()[i])
            if elem > prev_elem:
                prev_elem = elem
            else:
                result_line += "0 "
                break
        else:
            result_line += "1 "
        file.seek(0)
    file.seek(0, 2)
    file.write(result_line.strip())
