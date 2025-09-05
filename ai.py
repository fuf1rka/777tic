import random
op = 0
ol = 1
wwsup = 0
po = 1
pol =  0
part = -1
def find_all_winning_moves1(player, temp_board):
    winning_moves = []
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for line in lines:
        values = [temp_board[i] for i in line]
        if values.count(player) == 2 and values.count("") == 1:
            empty_index = line[values.index("")]
            winning_moves.append(empty_index)

    return winning_moves  # список всех подходящих индексов


def find_winning_move(player, buttons):
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # строки
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # столбцы
        [0, 4, 8], [2, 4, 6]  # диагонали
    ]

    for line in lines:
        values = [buttons[i]["text"] for i in line]
        if values.count(player) == 2 and values.count("") == 1:
            empty_index = line[values.index("")]
            return empty_index  # Индекс клетки для победы/защиты
    return None  # Нет выигрышного хода


def AI(first, idx, xod, buttons):
    global op
    global ol, wwsup, po,pol,part
    if first == 1:
        if ol == 1:
            www = [0,8,2,6,4]
            ww = random.choice(www)

            wwsup = ww
            ol = ol + 1
            return ww

        if ol > 1:
            if ol == 2:
                if wwsup in [0,8,2,6]:
                    print('2')
                    lose = find_winning_move("X", buttons)  # Блокировка игрока
                    win = find_winning_move("O", buttons)  # Выигрышный ход

                    if win is not None:
                        return win  # Если можно выиграть, возвращаем этот ход
                    elif lose is not None:
                        return lose  # Если нужно блокировать, возвращаем этот ход

                    if idx == 4:
                        po = 21
                        ol = ol + 1
                        if wwsup == 8 or wwsup == 0:
                            if wwsup == 0:
                                return 8
                            else:
                                return 0
                        if wwsup == 2 or wwsup == 6:
                            if wwsup == 2:

                                return 6
                            else:
                                return 2


            if po == 21:

                hh = [1,3,5,7]
                if idx in hh:

                    po = 1
                else:
                    if idx == 0:
                        po = 1
                        return 8
                    if idx == 8:
                        po = 1
                        return 0
                    if idx == 2:
                        po = 1
                        return 6
                    if idx == 6:
                        po = 1
                        return 2





            lose = find_winning_move("X", buttons)  # Блокировка игрока
            win = find_winning_move("O", buttons)  # Выигрышный ход

            if win is not None:
                return win  # Если можно выиграть, возвращаем этот ход
            elif lose is not None:
                return lose  # Если нужно блокировать, возвращаем этот ход



            temp_board = [btn["text"] for btn in buttons]
            empty_cells = [i for i, text in enumerate(temp_board) if text == ""]

            temp_temp = temp_board[:]

            for move2 in empty_cells:
                temp_temp[move2] = 'O'
                if len(find_all_winning_moves1('O', temp_temp)) >= 2:
                    THEBEST = move2

                    return
                temp_temp[move2] = ""  # Откатываем изменение
            if move2 > -1:
                return move2

            if empty_cells:
                temp_temp = temp_board[:]
                best_move = None

                for move in empty_cells:
                    temp_temp[move] = "O"
                    opponent_moves = [i for i in range(9) if temp_temp[i] == ""]
                    opponent_wins = False

                    for opp_move in opponent_moves:
                        temp_temp_copy = temp_temp[:]
                        temp_temp_copy[opp_move] = "X"
                        if len(find_all_winning_moves1("X", temp_temp_copy)) > 1:
                            opponent_wins = True
                            break

                    if not opponent_wins:
                        bs = 1
                        for move2 in empty_cells:
                            temp_temp[move2] = 'O'
                            if len(find_all_winning_moves1('O', temp_temp)) >= 2:
                                THEBEST = move2
                                bs = 0
                            temp_temp[move2] = ""  # Откатываем изменение

                        if bs == 0:
                            best_move = THEBEST
                        else:
                            best_move = move

                    temp_temp[move] = ""  # Откатываем изменение

                if best_move is not None:
                    return best_move
                else:
                    return random.choice(empty_cells)  # Случайный ход, если нет лучшего

            # Если ничего не найдено (на всякий случай)
        empty_cells = [i for i, btn in enumerate(buttons) if btn["text"] == ""]
        return random.choice(empty_cells) if empty_cells else None


    else:

        if xod == 1:
            if idx == 4:
                gg = [0, 2, 6, 8]
                return random.choice(gg)  # Возвращаем случайный угол
            if idx in [1, 3, 5, 7]:
                return 4  # Центр
            if idx in [0, 2, 6, 8]:
                return 4  # Центр

        if xod > 1:
            lose = find_winning_move("X", buttons)  # Блокировка игрока
            win = find_winning_move("O", buttons)   # Выигрышный ход

            if win is not None:
                return win  # Если можно выиграть, возвращаем этот ход
            elif lose is not None:
                return lose  # Если нужно блокировать, возвращаем этот ход

            if (buttons[0]['text'] == 'X' and buttons[8]['text'] == 'X') or (buttons[2]['text'] == 'X' and buttons[6]['text'] == 'X'):
                if op == 0:
                    return 3  # Стратегический ход против вилок

            temp_board = [btn["text"] for btn in buttons]
            empty_cells = [i for i, text in enumerate(temp_board) if text == ""]

            if empty_cells:
                temp_temp = temp_board[:]
                best_move = None

                for move in empty_cells:
                    temp_temp[move] = "O"
                    opponent_moves = [i for i in range(9) if temp_temp[i] == ""]
                    opponent_wins = False

                    for opp_move in opponent_moves:
                        temp_temp_copy = temp_temp[:]
                        temp_temp_copy[opp_move] = "X"
                        if len(find_all_winning_moves1("X", temp_temp_copy)) > 1:
                            opponent_wins = True
                            break

                    if not opponent_wins:
                        bs = 1
                        for move2 in empty_cells:
                            temp_temp[move2] = 'O'
                            if len(find_all_winning_moves1('O', temp_temp)) >= 2:
                                THEBEST = move2
                                bs = 0
                            temp_temp[move2] = ""  # Откатываем изменение

                        if bs == 0:
                            best_move = THEBEST
                        else:
                            best_move = move

                    temp_temp[move] = ""  # Откатываем изменение

                if best_move is not None:
                    return best_move
                else:
                    return random.choice(empty_cells)  # Случайный ход, если нет лучшего

        # Если ничего не найдено (на всякий случай)
        empty_cells = [i for i, btn in enumerate(buttons) if btn["text"] == ""]
        return random.choice(empty_cells) if empty_cells else None