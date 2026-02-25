# Защита лабораторной работы №12
# Гаев Дмитрий ИУ7-14Б

# Задание: распределить текст по заданной ширине с переносом слов по слогам


def separate_word(word_, alph):
    separated_word = []
    syllables = ''
    for sym in word_:
        syllables += sym
        if sym in alph:
            if sym == word_[-1]:
                break
            else:
                separated_word.append(syllables + '-')
    return separated_word


text = ['На столе лежала книга и стояла лампа. Книга была открыта на первой странице.',
        'Свет мягко освещал комнату и стол. В комнате стояла тишина.',
        'Каждый был погружен в свои мысли. Время текло незаметно.']
width = int(input('Введите желаемую ширину текста (>=40): '))
while width < 40:
    width = int(input('Введите желаемую ширину текста (>=40): '))
text1 = (' '.join(text)).split()
alphabet = 'ёуеыаоэяию'
text = []
line = ''
for ind in range(len(text1)):
    word = text1[ind]
    if len(line + word) <= width:
        line += word + ' '
    else:
        sep_word = separate_word(word, alphabet)
        for syl_ind in range(len(sep_word) - 1, -1, -1):
            part_of_word = sep_word[syl_ind]
            if len(line + part_of_word) <= width:
                line += part_of_word + ' '
                text.append(line.strip())
                line = word[len(part_of_word) - 1:] + ' '
                break
        else:
            text.append(line.strip())
            line = word + ' '
    if ind == len(text1) - 1:
        text.append(line.strip())

for line in text:
    print(line)
