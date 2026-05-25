import random 
from colorama import init , Fore, Style

init(autoreset=True)

wins=[(0,1,2),(3,4,5),(6,7,8),
      (0,3,6),(1,4,7),(2,5,8),
      (0,4,8),(2,4,6)]

def show(b):
    c=lambda x: Fore.GREEN + x if x=='X' else Fore.RED + x if x=='O' else Fore.YELLOW + x
    print(f"\n {c(b[0])} | {c(b[1])} | {c(b[2])} ")
    print(Fore.CYAN+"---+---+---")
    print(f" {c(b[3])} | {c(b[4])} | {c(b[5])} ")
    print(Fore.CYAN+"---+---+---")
    print(f" {c(b[6])} | {c(b[7])} | {c(b[8])} \n")

def choice():
    s=''
    while s not in ['X', 'O']:
        s=input(Fore.YELLOW+"Choose X or O: ").upper()
    return ('X', 'O') if s=='X' else ('O', 'X')
    
def win(b, s):
    return any(all(b[i]==s for i in w) for w in wins)

def full(b):
    return all(i in ['X', 'O'] for i in b)

def move(b, s):
    while True:
        m=input(Fore.GREEN+"Your move (1-9): ")
        if m.isdigit() and 1<=int(m)<=9 and b[int(m)-1] not in ['X', 'O']:
            b[int(m)-1]=s
            break

def ai(b, a, p):
    for s in [a, p]:
        for i in range(9):
            if b[i] not in ['X', 'O']:
                t=b[:]
                t[i]=s
                if win(t, s):
                    b[i]=a
                    return                 
    b[random.choice([i for i in range(9) if b[i] not in ['X', 'O']])]=a

def game():
    name = input(Fore.YELLOW+"Enter your name: ")

    while True:
        b=[str(i+1) for i in range(1, 10)]
        p,a=choice()
        turn = "Player"

        while True:
            show(b)
            if turn == "Player":
                move(b, p)

                if win(b, p):
                    show(b)
                    print(Fore.GREEN + f"Congratulations {name}, you win!")
                    break

                if full(b):
                    print(Fore.CYAN + "It's a draw!")
                    break

                turn = "AI"

            else:
                ai(b, a, p)

                if win(b, a):
                    show(b)
                    print(Fore.RED + "AI wins! Better luck next time.")
                    break

                if full(b):
                    print(Fore.CYAN + "It's a draw!")
                    break

                turn="Player"

        if input("play again? (y/n): ").lower() != 'y':
            print(Fore.CYAN + "Thanks for playing! Goodbye!")
            break

game()