import tkinter as tk
import os
import coada_mesaje
(NV, N, NE) = ((0, 0), (0, 1), (0, 2))
(V, C, E) = ((1, 0), (1, 1), (1, 2))
(SV, S, SE) = ((2, 0), (2, 1), (2, 2))
ALL = 'N' + 'S' + 'E' + 'W'

X_ = ('X', 'red')
O_ = ('0', 'blue')
class Game:
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
    def __init__(self, gui,message_queue, name1, name2, final, is_X):
        self.message_queue = message_queue
        self.name1 = name1
        self.name2 = name2
        self.gui = gui
        self.final = final

        self.tabla = [['A' for col in range(3)] for rand in range(3)]
        print(self.tabla)
        if is_X == True:
            self.me = X_
            self.op = O_
            self.my_turn = True
        else:
            self.me = O_
            self.op = X_
            self.my_turn = False

        self.gui.title('X si 0')

        self.gui.geometry('400x400')

        self.gui.rowconfigure(0,weight=1)
        self.gui.rowconfigure(1,weight=3)

        self.gui.columnconfigure(0,weight=1)
        
        self.score = tk.PanedWindow(self.gui)
        self.score.grid(row=0, column=0, sticky = ALL)

        self.game_window= tk.PanedWindow(self.gui)
        self.game_window.grid(row=1, column=0, sticky = ALL)

        self.game_window.columnconfigure(0,weight=1)
        self.game_window.columnconfigure(1,weight=1)
        self.game_window.columnconfigure(2,weight=1)

        self.game_window.rowconfigure(0,weight=1)
        self.game_window.rowconfigure(1,weight=1)
        self.game_window.rowconfigure(2,weight=1)

        self.careu_NV = tk.Button(master=self.game_window, text=' ', command=self.updateNV, font=('Helvetica',50))
        self.careu_NV.grid(row=0, column=0, sticky = ALL)

        self.careu_N = tk.Button(master=self.game_window, text=' ', command=self.updateN,font=('Helvetica',50))
        self.careu_N.grid(row=0, column=1, sticky = ALL)

        self.careu_NE = tk.Button(master=self.game_window, text=' ', command=self.updateNE,font=('Helvetica',50))
        self.careu_NE.grid(row=0, column=2, sticky = ALL)

        self.careu_V = tk.Button(master=self.game_window, text=' ', command=self.updateV,font=('Helvetica',50))
        self.careu_V.grid(row=1, column=0, sticky = ALL)


        self.careu_C = tk.Button(master=self.game_window, text=' ', command=self.updateC,font=('Helvetica',50))
        self.careu_C.grid(row=1, column=1, sticky = ALL)

        self.careu_E = tk.Button(master=self.game_window, text=' ', command=self.updateE,font=('Helvetica',50))
        self.careu_E.grid(row=1, column=2, sticky = ALL)

        self.careu_SV = tk.Button(master=self.game_window, text=' ', command=self.updateSV,font=('Helvetica',50))
        self.careu_SV.grid(row=2, column=0, sticky = ALL)

        self.careu_S = tk.Button(master=self.game_window, text=' ', command=self.updateS,font=('Helvetica',50))
        self.careu_S.grid(row=2, column=1, sticky = ALL)

        self.careu_SE = tk.Button(master=self.game_window, text=' ', command=self.updateSE,font=('Helvetica',50))
        self.careu_SE.grid(row=2, column=2, sticky = ALL)


        print(self.name1)
        print(self.name2)

        if self.my_turn == False:
            self.gui.after(10, self.wait())


    def updateNV(self):
        if self.my_turn == True:
            self.careu(self.careu_NV, NV,self.me)

    def updateN(self):
        if self.my_turn == True:
            self.careu(self.careu_N, N,self.me)

    def updateS(self):
        if self.my_turn == True:
            self.careu(self.careu_S, S,self.me)

    def updateE(self):
        if self.my_turn == True:
            self.careu(self.careu_E, E,self.me)

    def updateC(self):
        if self.my_turn == True:
            self.careu(self.careu_C, C,self.me)

    def updateV(self):
        if self.my_turn == True:
            self.careu(self.careu_V, V,self.me)

    def updateNE(self):
        if self.my_turn == True:
            self.careu(self.careu_NE, NE,self.me)

    def updateSE(self):
        if self.my_turn == True:
            self.careu(self.careu_SE, SE,self.me)

    def updateSV(self):
        if self.my_turn == True:
            self.careu(self.careu_SV, SV,self.me)

    def careu(self,careu_selectat,poz,who):
        if self.tabla[poz[0]][poz[1]] == 'A':
            careu_selectat.config(text = who[0], fg = who[1])
            self.tabla[poz[0]][poz[1]] = who[0]
            if who == self.me:
                str_poz = str(poz[0]) + ',' + str(poz[1])
                mesaj = self.name1 + ':' + str_poz
                coada_mesaje.send_message(self.message_queue, mesaj)
            if self.is_win(self.me) == True:
                print('win')
                self.final.append(1)
            elif self.is_win(self.op) == True:
                print('lose')
                self.final.append(-1)
            elif self.maybe_draw() == True:
                print('draw')
                self.final.append(0)
            else:
                self.my_turn = not (self.my_turn)
                if self.my_turn == False:
                    self.wait()
        elif self.my_turn == False:
            self.wait()




    def is_win(self, who):
        for rand in self.tabla:
            if(rand[0] == rand[1] and rand[1] == rand[2] and rand[2] == who[0]):
                return True
        for col in range(3):
            if(self.tabla[0][col] == self.tabla[1][col] and self.tabla[1][col] == self.tabla[2][col] and self.tabla[2][col] == who[0]):
                return True
        if (self.tabla[0][0] == self.tabla[1][1] and self.tabla[1][1] == self.tabla[2][2] and self.tabla[2][2] == who[0]):
                return True
        return False
    def maybe_draw(self):
        for rand in self.tabla:
            for elem in rand:
                if elem == 'A':
                    return False
        return True


    def wait(self):
        mesaj = coada_mesaje.smart_recive(self.message_queue, self.name1)
        print(mesaj)
        mesaj = mesaj.split(':')
        mutare = mesaj[1].split(',')
        mutare = tuple(int(elem) for elem in mutare)
        btn = self.poz_to_btn(mutare)
        self.careu(btn,mutare,self.op)





    def poz_to_btn(self, poz):
        if poz == NV:
            return self.careu_NV
        elif poz == N:
            return self.careu_N
        elif poz == NE:
            return self.careu_NE
        elif poz == SV:
            return self.careu_SV
        elif poz == S:
            return self.careu_S
        elif poz == SE:
            return self.careu_SE
        elif poz == V:
            return self.careu_V
        elif poz == E:
            return self.careu_E
        else:
            return self.careu_C


if __name__ == '__main__':


    root = tk.Tk()
    root.title('X si 0')
    a = None
    b = None
    c = None
    d = None
    joc = Game(root,a,b,c,d,d)
    root.mainloop()