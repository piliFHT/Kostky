import random
from collections import Counter


def roll(number_of_dices):
    min_value = 1
    max_value = 6
    rolling = [random.randint(min_value, max_value) for _ in range(number_of_dices)]
    return rolling


def calculate_score(rolls):
    processed_nums = set()
    counts = Counter(rolls)
    current_score = 0
    break_out = False
    dices_to_deduct = 0
    print(rolls)

    for num, count in counts.items():
        if len(rolls) == len(set(rolls)) and len(rolls) == 6:
            print("Padla ti postupka!")
            print(rolls)
            current_score += 2000
            dices_to_deduct = 6
            break
        if len(rolls) == 6 and all(count == 2 for count in counts.values()):
            print("Padly ti dvoojičky!")
            print(rolls)
            current_score += 1000
            dices_to_deduct = 6
            break

        if num == 1:
            score_multiplier = {1: 1, 2: 2, 3: 10, 4: 20, 5: 40, 6: 80}.get(count)
            current_score += (num * 100 * score_multiplier)
            processed_nums.add(num)
            dices_to_deduct += count
            print(f"Padla ti {count} jednička!" if count == 1 else f"{count}x jedna!")

        elif num == 5:
            score_multiplier = {1: 1, 2: 2, 3: 10, 4: 20, 5: 40, 6: 80}.get(count)
            current_score += (num * 10 * score_multiplier)
            processed_nums.add(num)
            dices_to_deduct += count
            print(f"Padlo ti {count} pět!" if count == 1 else f"{count}x pět!")

        elif num == 2 or num == 3 or num == 4 or num == 6:
            score_multiplier = {1: 0, 2: 0, 3: 1, 4: 2, 5: 4, 6: 8}.get(count)
            current_score += (num * 100 * score_multiplier)
            processed_nums.add(num)
            dices_to_deduct += count if count >= 3 else count == 0
            print(f"Padlo ti {count}x {num}!" if count >= 3 else "")

    for num, count in counts.items():
        if 1 not in rolls and 5 not in rolls and all(count < 3 for count in counts.values()):
            print("Nepadlo ti nic!")
            current_score = 0
            break_out = True
            break

    return current_score, dices_to_deduct, break_out


while True:
    players = input("Zadejte počet hráčů (2-8): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 8:
            break
        else:
            print("Musí být mezi 2-8 hráči.")
    else:
        print("Neplatný znak.. musí to být číslo!")

max_score = 10000
player_scores = [0 for _ in range(players)]
remaining_dices = [6 for _ in range(players)]

while max(player_scores) < max_score:
    for player_idx in range(players):
        remaining_dices[player_idx] = 6
        print("\n Hráč", player_idx + 1, "započal svůj tah\n")
        print("Zbývá ti", remaining_dices[player_idx], "kostek")
        print("Vaše celkové skóre je:", player_scores[player_idx], "\n")
        score = 0

        while True:
            should_roll = input("Chceš si hodit dále? (y): ")
            if should_roll.lower() != 'y':
                if player_scores[player_idx] < 500:
                    if score < 500:
                        print("Potřebuješ aspoň 500 bodů na začátek!\n")
                        continue

                    break
                break
            if remaining_dices[player_idx] == 0:
                print("Máš opět 6 kostek!")
                remaining_dices[player_idx] = 6

            num_dice = remaining_dices[player_idx]
            rolls = roll(num_dice)
            current_score, dice_to_deduct, break_out = calculate_score(rolls)
            score += current_score
            remaining_dices[player_idx] -= dice_to_deduct
            if break_out:
                score = 0
                break

            print("Skóre toto kolo:", score)
            print(f"Zbýva ti {remaining_dices[player_idx]} kostek")
        player_scores[player_idx] += score
        print("Celkové skóre hráče", player_idx + 1, "je", player_scores[player_idx], "bodů!")

max_score = max(player_scores)
winning_idx = player_scores.index(max_score)
print("\nHráč", winning_idx + 1, "vyhrál! Se skórem", max_score, "bodů!")
