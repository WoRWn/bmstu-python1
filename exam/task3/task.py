def road(m, i, j, count):
    if 0 <= i < len(m) and 0 <= j < len(m[0]):
        if m[i][j] in "<^>v":
            roads.append((i, j, count))
            if m[i][j] == "<":
                road(m, i, j-1, count + 1)
            elif m[i][j] == "^":
                road(m, i-1, j, count + 1)
            elif m[i][j] == ">":
                road(m, i, j+1, count + 1)
            else:
                road(m, i+1, j, count + 1)


with open("in.txt", "r", encoding="utf-8") as in_file:
    matrix = []
    while line := in_file.readline().rstrip("\n").split():
        matrix.append(line)

roads = []
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        road(matrix, i, j, 1)

max_len, max_ind = 0, 0
for i, elem in enumerate(roads):
    if elem[2] > max_len:
        max_len = elem[2]
        max_ind = i
max_road = roads[max_ind - max_len + 1: max_ind + 1]

new_line = [0] * len(matrix[0])
for elem in max_road:
    new_line[elem[1]] += 1
matrix.append(new_line)

sorted_indexes = sorted(range(len(matrix[0])), key=lambda k: matrix[-1][k], reverse=True)
sorted_matrix = []
for line in matrix:
    new_line = []
    for i in sorted_indexes:
        new_line.append(str(line[i]))
    sorted_matrix.append(new_line)

with open("out.txt", "w", encoding="utf-8") as out_file:
    for line in sorted_matrix:
        out_file.write(' '.join(line) + '\n')
