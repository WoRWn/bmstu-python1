from re import fullmatch

with open("in.txt", "r", encoding="utf-8") as in_file, open("out.txt", "w", encoding="utf-8") as out_file:
    max_len = 0
    while line := in_file.readline().rstrip('\n').split():
        if len(line) > max_len:
            max_len = len(line)
    indexes = []
    for i in range(max_len):
        in_file.seek(0)
        while line := in_file.readline().rstrip('\n').split():
            try:
                sym = line[i]
                if sym != "#":
                    break
            except IndexError:
                break
        else:
            indexes.append(i)
    in_file.seek(0)
    while line := in_file.readline().rstrip('\n').split():
        new_line = []
        counter = 0
        number_count = 0
        for i in range(len(line)):
            if fullmatch("^[+-]?[0-9]+([.][0-9]+)?([eE][+-]?[0-9]+)?$", line[i]):
                number_count += 1
            try:
                if i != indexes[counter]:
                    new_line.append(line[i])
                else:
                    counter += 1
            except IndexError:
                new_line.append(line[i])
        new_line.append(str(number_count))
        out_file.write(" ".join(new_line) + "\n")
