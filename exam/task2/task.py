def get_line_from_index(index, file):
    file.seek(0)
    line = ""
    for _ in range(index + 1):
        line = file.readline()
    return line


with open("in.txt", "r", encoding="utf-8") as in_file, open("out.txt", "w", encoding="utf-8") as out_file:
    while line := in_file.readline().rstrip("\n").split():
        max_len = max(len(x) for x in line)
        for sym_ind in range(max_len):
            new_line = ""
            for word_ind in range(len(line)):
                try:
                    new_line += f"{line[word_ind][sym_ind]} "
                except IndexError:
                    new_line += "  "
            out_file.write(new_line.rstrip(" ") + "\n")

with open("out.txt", "r", encoding="utf-8") as in_file, open("out2.txt", "w", encoding="utf-8") as out_file:
    arr = []
    count = 0
    while line := in_file.readline().rstrip("\n").split():
        arr.append([len(line), count])
        count += 1
    arr.sort(key=lambda x: x[0], reverse=True)
    for elem in arr:
        out_file.write(f"{get_line_from_index(elem[1], in_file)}")
