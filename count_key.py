#считаем исло вхождений буквы в исходныу строку
text_input = input()

# Создаём пустой словарь для досье на каждый символ
dossier = {}

# Перебираем символы вместе с их индексами
for index, char in enumerate(text_input):
    # Если символ ещё не попадался, заводим для него пустой список
    if char not in dossier:
        dossier[char] = []
    # Записываем индекс в список этого символа
    dossier[char].append(index)

print("Отчёт о буквенных следах:")
print(dossier)
