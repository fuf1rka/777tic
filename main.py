import tkinter as tk
import random
from tkinter import Label, Entry, Button, messagebox
from db import create_table, reg as reg_, select_user, hash_password, get_hash_password, v_password
from ai import find_all_winning_moves1, find_winning_move, AI
from flask_restx.utils import not_none
first = random.randint(0,1)

print(first)
op = 0
game_over = False
current_player = "O"
xod = 0
def main(window):
    window.geometry('600x600')
    def find_all_winning_moves1(player,temp_board):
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

    def find_winning_move(player):
        # Все возможные тройки (строки, столбцы, диагонали)
        lines = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # строки
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # столбцы
            [0, 4, 8], [2, 4, 6]  # диагонали
        ]

        for line in lines:
            values = [buttons[i]["text"] for i in line]

            # Считаем, сколько в линии player и сколько пустых
            if values.count(player) == 2 and values.count("") == 1:
                empty_index = line[values.index("")]
                return empty_index  # Индекс клетки для победы/защиты

        return None  # Нет выигрышного хода




    window.title("Крестики-нолики")
    # Создаем список для хранения кнопок
    buttons = []
    def print_text(text, color):
        print_label.config(text=text,foreground=color)

    def highlight_winner(a, b, c):
        buttons[a].config(bg="green")
        buttons[b].config(bg="green")
        buttons[c].config(bg="green")
    def check_winner():
        global game_over

        # Проверка строк
        for row in range(3):
            if buttons[row*3]["text"] == buttons[row*3+1]["text"] == buttons[row*3+2]["text"] != "":
                highlight_winner(row*3, row*3+1, row*3+2)
                game_over = True

                return

        # Проверка столбцов
        for col in range(3):
            if buttons[col]["text"] == buttons[col+3]["text"] == buttons[col+6]["text"] != "":
                highlight_winner(col, col+3, col+6)
                game_over = True
                return

        # Проверка диагоналей
        if buttons[0]["text"] == buttons[4]["text"] == buttons[8]["text"] != "":
            highlight_winner(0, 4, 8)
            game_over = True
            return
        if buttons[2]["text"] == buttons[4]["text"] == buttons[6]["text"] != "":
            highlight_winner(2, 4, 6)
            game_over = True

            return

        # Проверка на ничью
        if all(btn["text"] != "" for btn in buttons):
            game_over = True
            print("Ничья!")
            print_text('Ничья', 'blue')

    def cell_click(idx):
        global current_player, game_over, xod, first

        if game_over:
            print_text('Игра окончена', 'green')
            return  # Игра завершена, клики игнорируются

        button = buttons[idx]  # Получаем кнопку по координатам

        if button["text"] == "":  # Клетка пуста
            button["text"] = "X"
            xod = xod + 1
            check_winner()  # Проверяем победу
            xodi = AI(first,idx, xod,buttons)
            if xodi is not None:
                buttons[xodi]['text'] = 'O'


            check_winner()


    for row in range(3):
        for col in range(3):
            idx = row * 3 + col  # Вычисляем индекс
            button = tk.Button(
                window,
                #font=(None, 20),
                text="",
                width=28,
                height=12,
                command=lambda idx=idx: cell_click(idx)
            )
            button.grid(row=row, column=col)
            buttons.append(button)
    if first == 1:
        xod = AI(first,0,0,buttons)
        button = buttons[xod]
        button['text'] = 'O'
    print_label = Label(window, text='', font=(None, 16))
    print_label.grid(row=3, column=0, columnspan=3)


def reg(window):
    create_table()
    def regist():
        login = login_entry.get()
        password = password_entry.get()
        if login and password:
            if reg_(login, password):
                messagebox.showinfo('Success','Success')
            else:
                messagebox.showerror('Error', 'Error')
        else:
            messagebox.showerror('Error', 'Error entry login or/and password')

    def auth():
        login = login_entry.get()
        password = password_entry.get()
        if select_user(login):
            hash_password = get_hash_password(login)
            if v_password(hash_password, password):
                messagebox.showinfo('Success', 'Success')
                content_frame.destroy()
                main(window)
            else:
                messagebox.showerror('Error', 'Error password')
        else:
            messagebox.showerror('Error', 'Error login')

    content_frame = tk.Frame(window)
    content_frame.pack(fill='both', expand=True)
    login_label = Label(content_frame, text='Login: ', font=(None, 20))
    login_label.pack(padx=10, pady=10)
    login_entry = Entry(content_frame, font=(None, 20))
    login_entry.pack(padx=10, pady=10)

    password_label = Label(content_frame, text='Password: ', font=(None, 20))
    password_label.pack(padx=10, pady=10)
    password_entry = Entry(content_frame, font=(None, 20), show='*')
    password_entry.pack(padx=10, pady=10)

    btn_reg = Button(content_frame, text='reg', font=(None, 30), command=regist)
    btn_reg.pack(padx=10, pady=10)

    btn_auth = Button(content_frame, text='login', font=(None, 30), command=auth)
    btn_auth.pack(padx=10, pady=10)



window = tk.Tk()
#main(window)
window.geometry('800x600')
reg(window)

window.mainloop()
if __name__ == '__main__':
    pass
#   main()