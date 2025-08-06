from moduls.klassis import lotery_bill
import random
gamer_name_list = []
gamer_list = []
num_gamer = 0
win_game = False
while True:
    try:
        comp_game = input('Игра с компьютером? (да/нет)')
        if comp_game == 'да' or comp_game == 'Да':
            comp = True
        elif comp_game == 'нет' or comp_game == 'Нет':
            comp = False
        num_gamer = int(input('Введите количество игроков (людей)'))
        break
    except:
        print('Введите количество игроков цифрой')
if num_gamer > 0 and gamer_list == []:
    [gamer_name_list.append(f'Игрок {i + 1}') for i in range(num_gamer)]
    if comp:
        gamer_name_list.append((f'Компьютер'))
    [gamer_list.append(lotery_bill(name=gamer_name_list[i])) for i in range(len(gamer_name_list))]
    bingo_barrel_list = random.sample(range(1, 91), 90)
else:
    bingo_barrel_list = []
for bingo_barrel in bingo_barrel_list:
    if comp:
        if len(gamer_name_list) == 1:
            print('Все игроки проиграли')
            break
    else:
        if len(gamer_name_list) == 1:
            print(f'{gamer_name_list[0]} победил!!!')
            break
    if win_game == True:
        print(f'Игрок {gamer_name_list[i]} победил!!!')
        break
    for i in range(num_gamer):
        win_game = gamer_list[i].cross_check_win()
        if win_game == True:
            break
    [[print(gamer_list[i].bill_out()[j]) for j in range(4)] for i in range(len(gamer_name_list))]
    print(f'Выпадает боченок номер {bingo_barrel}')
    for j in range(len(gamer_name_list)):
        if gamer_name_list[j] == 'Компьютер':
            step_bot = lotery_bill.cross_out(gamer_list[j], bingo_barrel)
        else:
            ch = input(f'{gamer_name_list[j]} хотите зачеркнуть {bingo_barrel} на своей карточе?\n(1. Да/2. Нет) :')
            if ch == '1' or ch == 'Да':
                step = lotery_bill.cross_out(gamer_list[j], bingo_barrel)
                if step == False:
                    print(f'Игрок {gamer_name_list[j]} проиграл')
                    gamer_list.remove(gamer_list[j])
                    gamer_name_list.remove(gamer_name_list[j])
                    break
            elif ch == '2' or ch == 'Нет':
                step = lotery_bill.cross_check(gamer_list[j], bingo_barrel)
                if step == False:
                    print(f'Игрок {gamer_name_list[j]} проиграл')
                    gamer_list.remove(gamer_list[j])
                    gamer_name_list.remove(gamer_name_list[j])
                    break
            else:
                print('Неправильный выбор')


