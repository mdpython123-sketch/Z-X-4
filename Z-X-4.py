import os
import sys
import time

R = "\033[1;31m"
G = "\033[1;32m"
Y = "\033[1;33m"
C = "\033[1;36m"
W = "\033[1;37m"
RESET = "\033[0m"

def banner():
    os.system("clear")
    print(f"{R}╔══════════════════════════════╗")
    print(f"{R}║ {Y}⚡ Z-X-4 | VIP TOOL BY ROHAN {R}║")
    print(f"{R}╚══════════════════════════════╝{RESET}")
    print(f"{C}  Owner: ROHAN | Z X 4 | VIP")
    print(f"  GitHub: github.com/mdpython123-sketch{RESET}")
    print("")

def menu():
    banner()
    print(f"{G}[1] {W}Termux Setup")
    print(f"{G}[2] {W}System Info")
    print(f"{G}[3] {W}My Tools Folder")
    print(f"{G}[0] {W}Exit")
    print("")
    choice = input(f"{Y}Z-X-4 > Choose: {RESET}")

    if choice == "1":
        print(f"\n{G}Termux Setup Starting...{RESET}")
        os.system("pkg update && pkg upgrade -y")
        os.system("pkg install git python python-pip php nano vim curl wget -y")
        print(f"\n{G}Setup Done!{RESET}")
        input("\nEnter চাপ দাও...")
        menu()
    elif choice == "2":
        print(f"\n{C}System Info:{RESET}")
        os.system("uname -a")
        os.system("python --version")
        os.system("pwd")
        input("\nEnter চাপ দাও...")
        menu()
    elif choice == "3":
        print(f"\n{G}Tools Folder বানাচ্ছি...{RESET}")
        os.system("mkdir -p ~/Tools ~/Scripts")
        os.system("ls ~/")
        input("\nEnter চাপ দাও...")
        menu()
    elif choice == "0":
        print(f"\n{R}Bye Bye ROHAN VIP!{RESET}")
        sys.exit()
    else:
        print(f"\n{R}ভুল নাম্বার! আবার দাও{RESET}")
        time.sleep(1)
        menu()

if __name__ == "__main__":
    menu() 
