import tkinter as tk
from game import Game
import DatabaseManager
from username import EnterUser
import coada_mesaje


def get_name():
    while True:
        rasp = list()
        root = tk.Tk()
        joc = EnterUser(root, rasp)
        root.mainloop()
        rasp[0] = rasp[0][:-1]
        if(len(rasp[0])):
            break
    return rasp[0]


if __name__ == '__main__':
    usr = get_name()
    print(usr)
    rezultat = list()
    root = tk.Tk()
    (message_queue, first) = coada_mesaje.build_message_queue(-1)
    print(first)
    if first == True:
        mesaj = usr + ':' + usr
        coada_mesaje.send_message(message_queue,mesaj)
        msj = coada_mesaje.smart_recive(message_queue,usr)
        usr_op = (msj.split(':'))[1]
        print(usr +' ' + usr_op)
        joc = Game(root,message_queue,usr,usr_op,rezultat,True)
    else:
        msj = coada_mesaje.smart_recive(message_queue,usr)
        usr_op = (msj.split(':'))[1]
        mesaj = usr + ':' + usr
        coada_mesaje.send_message(message_queue,mesaj)
        print(usr +' ' + usr_op)
        joc = Game(root,message_queue,usr,usr_op,rezultat,False)
    root.mainloop()