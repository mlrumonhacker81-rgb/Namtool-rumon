#!/usr/bin/python3

import os
import time

def banner():
    os.system("clear")
    print("\033[1;36m")
    print("█████╗██╗  ██╗    ██████╗ ██╗   ██╗███╗   ███╗ ██████╗ ███╗   ██╗")
    print("██╔════╝██║  ██║    ██╔══██╗██║   ██║████╗ ████║██╔═══██╗████╗  ██║")
    print("█████╗  ███████║    ██████╔╝██║   ██║██╔████╔██║██║   ██║██╔██╗ ██║")
    print("██╔══╝  ██╔══██║    ██╔══██╗██║   ██║██║╚██╔╝██║██║   ██║██║╚██╗██║")
    print("███████╗██║  ██║    ██║  ██║╚██████╔╝██║ ╚═╝ ██║╚██████╔╝██║ ╚████║")
    print("╚══════╝╚═╝  ╚═╝    ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝")
    print("")
    print("     EH RUMON ADVANCED TOOLKIT - 100 TOOLS EDITION")
    print("     [ Dev: EH RUMON ]  [ Team: Cyber Shield ]  [ v1.5 ]")
    print("")
    print("     ADMIN : @EHRUMON")
    print("\033[0m")

def menu():
    print("")
    print("[1] System Information")
    print("[2] IP Lookup")
    print("[3] Port Scan")
    print("[4] Website Info")
    print("[5] Device Info")
    print("[0] Exit")
    print("")

def systeminfo():
    os.system("uname -a")

def iplookup():
    ip = input("Enter IP : ")
    os.system("curl ipinfo.io/" + ip)

def portscan():
    target = input("Target IP : ")
    os.system("nmap " + target)

def webinfo():
    site = input("Website : ")
    os.system("whois " + site)

def deviceinfo():
    os.system("neofetch")

while True:

    banner()
    menu()

    choice = input("Select Option : ")

    if choice == "1":
        systeminfo()

    elif choice == "2":
        iplookup()

    elif choice == "3":
        portscan()

    elif choice == "4":
        webinfo()

    elif choice == "5":
        deviceinfo()

    elif choice == "0":
        exit()

    else:
        print("Invalid Option")

    input("\nPress Enter To Continue")