import tkinter as tk
ALL = 'N' + 'S' + 'E' + 'W'


class EnterUser:
    def __init__(self, gui,sUsername : list()):
        self.sUsername = sUsername
        self.gui = gui
        self.gui.title('Insert Username')
        self.gui.geometry('500x375')
        self.gui.minsize(width='500',height='375')
        self.gui.maxsize(width='500',height='375')

        self.gui.rowconfigure(0, weight=1)
        self.gui.rowconfigure(1, weight=1)

        self.gui.columnconfigure(0, weight=1)

        self.topFrame = tk.Frame(master=self.gui)
        self.topFrame.grid(row=0, column=0, sticky=ALL)

        self.topFrame.columnconfigure(0, weight=1)
        self.topFrame.columnconfigure(1, weight=3)

        self.topFrame.rowconfigure(0, weight=0)

        self.bottomFrame = tk.Frame(master=self.gui)
        self.bottomFrame.grid(row=1, column=0, sticky=ALL)

        self.bottomFrame.columnconfigure(0, weight = 1)
        self.bottomFrame.rowconfigure(0, weight = 1)

        self.Username_lbl = tk.Label(self.topFrame, text="Username:")
        self.Username_lbl.grid(row=0, column=0, sticky=ALL)

        self.Username_txtBox = tk.Text(master=self.topFrame,width=50, height=1)
        self.Username_txtBox.insert(tk.END, 'Username')
        self.Username_txtBox.grid(row=0, column=1, sticky=ALL)

        self.Done_btn = tk.Button(master=self.bottomFrame, text = 'Done', command = self.done_btn)
        self.Done_btn.grid(row=0, column = 0, sticky = 'SE')



    def done_btn(self):
        self.sUsername.append(self.Username_txtBox.get("1.0", tk.END))
        self.gui.destroy()



if __name__ == '__main__':

    while True:
        rasp = list()
        root = tk.Tk()
        joc = EnterUser(root, rasp)
        root.mainloop()
        rasp[0] = rasp[0][:-1]
        if(len(rasp[0])):
            break
    print(rasp[0])