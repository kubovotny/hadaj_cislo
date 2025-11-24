import random
import tkinter as tk

from Plocha import Aplikacia
myslim_na_cislo = random.randrange(0,100)
max_pokusov = 10
pokus = 0
def game_over():
    root.destroy()

def moja_funkcia(cislo):
    global myslim_na_cislo, max_pokusov, pokus
    # ak neuhadne číslo, pridaj do pokusu 1
    # keď počet pokusov bude viac ako max_pokusov tak konči
    if cislo == 5:
        game_over()




root = tk.Tk()
app = Aplikacia(root, moja_funkcia)
root.mainloop()
