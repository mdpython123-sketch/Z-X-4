import os, sys, time, random, secrets, string, socket

R="\033[1;31m"; G="\033[1;32m"; Y="\033[1;33m"; B="\033[1;34m"; P="\033[1;35m"; C="\033[1;36m"; W="\033[1;37m"; RESET="\033[0m"

def slow(t,d=0.02):
    for ch in t:
        print(ch,end='',flush=True); time.sleep(d)
    print()

def intro():
    os.system("clear")
    slow(f"{R}[ SYSTEM BREACH DETECTED ]{RESET}",0.04)
    time.sleep(0.3); os.system("clear")
    slow(f"{G}>>> ENCRYPTED CONNECTION ESTABLISHED{RESET}",0.04)
    slow(f"{G}>>> WELCOME BACK, ROHAN{RESET}",0.04)
    time.sleep(0.6); os.system("clear")
    print(f"{R}  Z-X-4  ")
    print(f"{R}  VIP ACCESS ONLY{RESET}")
    time.sleep(0.7)

def banner():
    os.system("clear")
    print(f"{R}╔══════════════════════════════════╗")
    print(f"{R}║ {Y}Z-X-4 | VIP TOOL BY ROHAN {R}       ║")
    print(f"{R}╚══════════════════════════════════╝{RESET}")
    print(f"{C} USER: ROHAN | STATUS: {G}GHOST MODE ON{RESET}")
    print(f"{C} GitHub: github.com/mdpython123-sketch{RESET}\n")

def back():
    input(f"\n{Y}Press Enter to go back...{RESET}"); menu()

def hacker_terminal():
    banner()
    print(f"{G}HACKER TERMINAL - Type 'help' or 'exit'{RESET}\n")
    while True:
        cmd=input(f"{R}root@Z-X-4:~# {RESET}")
        if cmd=="exit": break
        elif cmd=="help": print("Commands: hack, scan, ghost, clear, exit")
        elif cmd=="hack":
            for i in range(5): print(f"{G}Injecting payload... {random.randint(10,99)}%{RESET}"); time.sleep(0.3)
            print(f"{R}ACCESS DENIED - JUST SIMULATION{RESET}")
        elif cmd=="scan":
            print(f"{C}Scanning network... Found {random.randint(3,15)} devices{RESET}")
        elif cmd=="ghost": print(f"{G}You are now invisible...{RESET}")
        elif cmd=="clear": os.system("clear")
        else: print(f"{Y}Command executed: {cmd}{RESET}")
    back()

def dark_web():
    banner()
    print(f"{P}DARK WEB SIMULATOR{RESET}")
    slow(f"{C}Connecting via TOR...{RESET}",0.04)
    time.sleep(0.5)
    sites=["hidden-market.onion","ghost-chat.onion","vip-zone.onion","dark-forum.onion"]
    for s in sites: print(f"{G}Found: {s}{RESET}"); time.sleep(0.3)
    print(f"\n{Y}This is simulation for fun only.{RESET}")
    back()

def net_scan():
    banner()
    print(f"{C}Scanning Your Network...{RESET}")
    try:
        h=socket.gethostname(); ip=socket.gethostbyname(h)
        print(f"Your Device: {h}"); print(f"Your IP: {ip}")
    except: print("No Network")
    for i in range(5): print(f"{G}Device {i+1}: 192.168.0.{random.randint(2,200)} - ONLINE{RESET}"); time.sleep(0.3)
    back()

def pass_crack():
    banner()
    target=input("Enter Target Username: ")
    print(f"\n{R}Cracking password for {target}...{RESET}")
    chars="abcdefghijklmnopqrstuvwxyz0123456789@#$"
    for i in range(8):
        print(f" Trying: {''.join(random.choice(chars) for _ in range(8))}"); time.sleep(0.3)
    print(f"\n{Y}SIMULATION COMPLETE - No real hacking here.{RESET}")
    back()

def matrix():
    banner()
    print(f"{G}MATRIX MODE - CTRL+C to stop{RESET}")
    try:
        for _ in range(50):
            print(''.join(random.choice("01Z X 4 ROHAN VIP") for _ in range(55))); time.sleep(0.04)
    except: pass
    back()

def anon_mode():
    banner()
    slow(f"{G}Activating Anonymous Mode...{RESET}",0.04)
    slow(f"{G}IP Masked... Location Hidden... Identity Erased...{RESET}",0.04)
    print(f"\n{P}You are now ANONYMOUS - Z-X-4{RESET}")
    back()

def menu():
    banner()
    print(f"{G}[01] {W}Hacker Terminal")
    print(f"{G}[02] {W}Dark Web Simulator")
    print(f"{G}[03] {W}Network Scanner")
    print(f"{G}[04] {W}Password Cracker Simulator")
    print(f"{G}[05] {W}Anonymous Mode")
    print(f"{G}[06] {W}Matrix Effect")
    print(f"{G}[07] {W}Fake IP Tracker")
    print(f"{G}[08] {W}Termux Full Setup")
    print(f"{G}[09] {W}System Info")
    print(f"{G}[10] {W}Strong Password Maker")
    print(f"{G}[11] {W}Banner Maker")
    print(f"{G}[12] {W}About ROHAN VIP")
    print(f"{R}[00] {W}Exit")
    print("")
    c=input(f"{Y}Z-X-4 > Choose: {RESET}")
    if c in ["1","01"]: hacker_terminal()
    elif c in ["2","02"]: dark_web()
    elif c in ["3","03"]: net_scan()
    elif c in ["4","04"]: pass_crack()
    elif c in ["5","05"]: anon_mode()
    elif c in ["6","06"]: matrix()
    elif c in ["7","07"]:
        banner(); t=input("Enter Name: "); print(f"\n{G}Tracking {t}..."); time.sleep(1); print(f"{Y}IP: 192.168.{random.randint(1,255)}.{random.randint(1,255)} - SIMULATION{RESET}"); back()
    elif c in ["8","08"]: banner(); os.system("pkg update -y && pkg install git python -y"); print("Done!"); back()
    elif c in ["9","09"]: banner(); os.system("uname -a"); os.system("python --version"); back()
    elif c in ["10","10"]:
        pw=''.join(secrets.choice(string.ascii_letters+string.digits+"@#$") for _ in range(12)); print(f"\n{G}Password: {Y}{pw}{RESET}"); back()
    elif c in ["11","11"]: banner(); n=input("Enter Name: "); print(f"=== {n} | Z-X-4 VIP ==="); back()
    elif c in ["12","12"]: banner(); print(f"{P}ROHAN | Z X 4 | VIP\nGitHub: mdpython123-sketch{RESET}"); back()
    elif c in ["0","00"]: print(f"\n{R}Z-X-4 CLOSED - STAY GHOST{RESET}"); sys.exit()
    else: print(f"{R}Wrong Number!{RESET}"); time.sleep(1); menu()

if __name__=="__main__":
    intro(); menu()
