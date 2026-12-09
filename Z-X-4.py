import os, sys, time, secrets, string

R="\033[1;31m"; G="\033[1;32m"; Y="\033[1;33m"; P="\033[1;35m"; C="\033[1;36m"; W="\033[1;37m"; RESET="\033[0m"

def slow(text, delay=0.03):
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()

def horror_intro():
    os.system("clear")
    for i in range(3):
        print(f"{R}WARNING: UNKNOWN ACCESS DETECTED{RESET}")
        time.sleep(0.3)
        os.system("clear")
        time.sleep(0.2)
    slow(f"{R}>>> HACKING INTO SYSTEM...{RESET}", 0.05)
    time.sleep(0.4)
    slow(f"{R}>>> BYPASSING SECURITY...{RESET}", 0.05)
    time.sleep(0.4)
    slow(f"{G}>>> ACCESS GRANTED{RESET}", 0.05)
    time.sleep(0.5)
    os.system("clear")
    time.sleep(0.6)
    print(f"{R}      .-\"\"\"\"\"-.")
    print(f"    .'        '.")
    print(f"   /   XX XX   \\")
    print(f"  |    ROHAN    |")
    print(f"   \\  Z-X-4  /")
    print(f"    '.        .'")
    print(f"      '-....-' {RESET}")
    time.sleep(0.8)

def banner():
    os.system("clear")
    print(f"{R}╔══════════════════════════════════╗")
    print(f"{R}║ {Y}Z-X-4 | VIP TOOL BY ROHAN {R}       ║")
    print(f"{R}╚══════════════════════════════════╝{RESET}")
    print(f"{C}  Owner: ROHAN | Z X 4 | VIP")
    print(f"  GitHub: github.com/mdpython123-sketch")
    print(f"  Status: {G}ONLINE {R}DANGER MODE{RESET}")
    print("")

def menu():
    banner()
    print(f"{G}[01] {W}Termux Full Setup")
    print(f"{G}[02] {W}System Info")
    print(f"{G}[03] {W}My Tools Folder")
    print(f"{G}[04] {W}Banner Maker")
    print(f"{G}[05] {W}Strong Password Maker")
    print(f"{G}[06] {W}IP / Internet Check")
    print(f"{G}[07] {W}Storage Cleaner")
    print(f"{G}[08] {W}Python Update")
    print(f"{G}[09] {W}About ROHAN VIP")
    print(f"{R}[00] {W}Exit")
    print("")
    c = input(f"{Y}Z-X-4 > Choose: {RESET}")
    if c in ["1","01"]:
        print(f"\n{G}Setup Starting...{RESET}"); os.system("pkg update -y && pkg install git python php nano curl wget -y")
        input("\nPress Enter..."); menu()
    elif c in ["2","02"]:
        print(f"\n{C}System:{RESET}"); os.system("uname -a"); os.system("python --version"); os.system("pwd"); input("\nPress Enter..."); menu()
    elif c in ["3","03"]:
        os.system("mkdir -p ~/Tools ~/Scripts"); os.system("ls ~/"); input("\nPress Enter..."); menu()
    elif c in ["4","04"]:
        name = input("Enter Your Name: "); print(f"=== {name} | Z-X-4 VIP ==="); input("\nPress Enter..."); menu()
    elif c in ["5","05"]:
        pw = ''.join(secrets.choice(string.ascii_letters+string.digits+"@#$") for _ in range(12))
        print(f"\n{G}Your Password: {Y}{pw}{RESET}"); input("\nPress Enter..."); menu()
    elif c in ["6","06"]:
        print(f"\n{C}Checking Internet...{RESET}"); os.system("ping -c 2 google.com"); input("\nPress Enter..."); menu()
    elif c in ["7","07"]:
        print(f"\n{Y}Cleaning...{RESET}"); os.system("pkg clean -y"); print("Done!"); input("\nPress Enter..."); menu()
    elif c in ["8","08"]:
        os.system("python -m pip install --upgrade pip"); input("\nPress Enter..."); menu()
    elif c in ["9","09"]:
        print(f"\n{P}ROHAN | Z X 4 | VIP\nTermux King\nGitHub: mdpython123-sketch{RESET}"); input("\nPress Enter..."); menu()
    elif c in ["0","00"]:
        print(f"\n{R}Z-X-4 CLOSED... BYE ROHAN!{RESET}"); sys.exit()
    else:
        print(f"\n{R}Wrong Number!{RESET}"); time.sleep(1); menu()

if __name__ == "__main__":
    horror_intro()
    menu()
