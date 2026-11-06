def total(*scores):
    summa = 0

    for score in scores:
        summa = summa + score

    return summa


def parse_line(line):
    name, *parts = line.split()

    if len(parts) == 0:
        raise ValueError("нет очков")

    scores = []

    for part in parts:
        scores.append(int(part))

    return name, scores


def make_rating(totals):
    rating = sorted(totals.items(), key=lambda x: (-x[1], x[0]))

    return rating


def print_rating(rating):
    for i in range(len(rating)):
        name, summa = rating[i]

        print(i + 1, ".", name, "—", summa)


players = {}

print('Вводите результаты: имя и очки через пробел. Чтобы закончить, введите «стоп».')

while True:
    line = input("> ")

    if line.strip().lower() == "стоп":
        break

    try:
        name, scores = parse_line(line)
        players[name] = scores

    except ValueError as error:
        print("Строка пропущена:", error)


totals = {}

for name in players:
    scores = players[name]

    totals[name] = total(*scores)


rating = make_rating(totals)

print()
print("--- Рейтинг ---")

print_rating(rating)


ten_players = []

for name in players:
    if 10 in players[name]:
        ten_players.append(name)

ten_players.sort()

print()

if len(ten_players) > 0:
    print("Набирали 10 очков:", ", ".join(ten_players))
else:
    print("Никто не набирал 10 очков")


if len(rating) > 0:
    while True:
        print()

        try:
            kol = int(input(
                "Сколько лучших показать (1-" +
                str(len(rating)) +
                "): "
            ))

            if kol < 1 or kol > len(rating):
                raise ValueError(
                    "нужно число от 1 до " + str(len(rating))
                )

            break

        except ValueError as error:
            print("Ошибка:", error)

    top = rating[:kol]

    print()
    print("--- Топ-" + str(kol) + " ---")

    print_rating(top)
else:
    print()
    print("Нет игроков для построения рейтинга.")