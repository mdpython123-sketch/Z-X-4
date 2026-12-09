import os, time, sys

R="\033[1;31m"; G="\033[1;32m"; Y="\033[1;33m"; P="\033[1;35m"; C="\033[1;36m"; W="\033[1;37m"; RESET="\033[0m"

def head():
    os.system("clear")
    print(f"{P}╔══════════════════════════════╗")
    print(f"{P}║ {Y}Z-X-4 DESIGNER | BY ROHAN {P}  ║")
    print(f"{P}╚══════════════════════════════╝{RESET}\n")

def back():
    input(f"\n{Y}Press Enter to go back...{RESET}"); menu()

def show(title, lines):
    head()
    print(f"{Y}  {title}{RESET}")
    print(f"{C}  {'='*30}{RESET}")
    for l in lines: print(l)
    print(f"{C}  {'='*30}{RESET}")
    back()

def menu():
    head()
    print(f"{G}[1] Proposal - Will You Be Mine?")
    print(f"[2] Love Forever")
    print(f"[3] Happy Birthday Premium")
    print(f"[4] Best Friendship")
    print(f"[5] VIP King Banner")
    print(f"[6] Broken Heart Sad")
    print(f"[7] King & Queen")
    print(f"[8] Wedding Wishes")
    print(f"[9] Sorry / Miss You")
    print(f"[10] Good Night Love")
    print(f"{R}[0] Exit{RESET}")
    c=input(f"\n{Y}Z-X-4 > Choose: {RESET}")
    if c=="1":
        a=input("Boy Name: "); b=input("Girl Name: ")
        show(f"PROPOSAL",[f"{R}      .--.      {RESET}",f"{R}   . (    ).   {RESET}",f"{R}  (  LOVE  )  {RESET}",f"{W}   {a} + {b}   {RESET}",f"{R}    '----'    {RESET}",f"",f"{W}  Will You Be Mine Forever?{RESET}",f"{W}  I promise to stay with you...{RESET}"])
    elif c=="2":
        a=input("Your Name: "); b=input("Lover Name: ")
        show("LOVE FOREVER",[f"{R}  ♥  {a}  ♥  {b}  ♥{RESET}",f"",f"{W}  Forever & Always, No Matter What...{RESET}",f"{W}  You Are My Home...{RESET}"])
    elif c=="3":
        a=input("Name: ")
        show("HAPPY BIRTHDAY",[f"{Y}   * * * * *{RESET}",f"{P}  HAPPY BIRTHDAY {a}{RESET}",f"{Y}   * * * * *{RESET}",f"",f"{W}  May Your Life Be Full Of Love & Success{RESET}"])
    elif c=="4":
        a=input("Friend 1: "); b=input("Friend 2: ")
        show("FRIENDSHIP",[f"{C}  {a}  = = =  {b}{RESET}",f"",f"{W}  True Friends Never Leave...{RESET}",f"{W}  Brothers From Different Mothers...{RESET}"])
    elif c=="5":
        a=input("Your Name: ")
        show("VIP KING",[f"{Y}  ╔══════════════╗{RESET}",f"{Y}  ║  VIP : {a}  ║{RESET}",f"{Y}  ║  KING OF Z-X-4 ║{RESET}",f"{Y}  ╚══════════════╝{RESET}",f"",f"{W}  Respect Is Earned, Not Given...{RESET}"])
    elif c=="6":
        a=input("Your Name: ")
        show("BROKEN HEART",[f"{R}  Heart Broken...{RESET}",f"{W}  {a} Loved Truly...{RESET}",f"{W}  But Still Smiling...{RESET}",f"{W}  Time Will Heal Everything...{RESET}"])
    elif c=="7":
        a=input("King Name: "); b=input("Queen Name: ")
        show("KING & QUEEN",[f"{Y}  KING  : {a}{RESET}",f"{P}  QUEEN : {b}{RESET}",f"",f"{W}  Made For Each Other...{RESET}",f"{W}  Royal Love Story...{RESET}"])
    elif c=="8":
        a=input("Groom: "); b=input("Bride: ")
        show("WEDDING",[f"{G}  *** WEDDING ***{RESET}",f"{Y}  {a}  WEDS  {b}{RESET}",f"",f"{W}  Together Forever, Till The End...{RESET}"])
    elif c=="9":
        a=input("Your Name: "); b=input("Her/His Name: ")
        show("SORRY / MISS YOU",[f"{W}  {a} -> {b}{RESET}",f"",f"{W}  I Am Sorry... I Miss You So Much...{RESET}",f"{W}  Please Come Back...{RESET}"])
    elif c=="10":
        a=input("Your Name: "); b=input("Lover Name: ")
        show("GOOD NIGHT",[f"{C}  Good Night {b}{RESET}",f"",f"{W}  Dream Of Me... - {a}{RESET}",f"{W}  Sleep Tight, My Love...{RESET}"])
    elif c=="0":
        print(f"\n{R}Thanks For Using Z-X-4 Designer...{RESET}"); sys.exit()
    else:
        print("Wrong!"); time.sleep(1); menu()

menu()
