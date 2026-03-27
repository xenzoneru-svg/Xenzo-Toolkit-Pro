#!/usr/bin/env python3
"""
Xenzo Toolkit Pro v4.0 – Ultimate Edition
Created by @xenzoneru | https://t.me/XenzoNeRu
"""

import os
import sys
import time
import random
import json
import string
import socket
import hashlib
import base64
import subprocess
import threading
import requests
from datetime import datetime
from urllib.parse import urlparse

# ========== CONFIGURATION ==========
VERSION = "4.0 Ultimate"
CREATOR = "@xenzoneru"
CHANNEL = "https://t.me/XenzoNeRu"
AUTHOR = "Xenzo NeRu"
CONFIG_FILE = os.path.join(os.path.expanduser("~"), ".xenzo_config.json")

# ========== COLORS ==========
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"

# ========== UTILITIES ==========
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def press_enter():
    input(f"\n{YELLOW}[Press Enter to continue]{RESET}")

def loading_animation(text="Loading", duration=0.8):
    chars = ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷']
    for i in range(int(duration * 10)):
        print(f"\r{text} {chars[i % len(chars)]}", end='')
        time.sleep(0.1)
    print("\r" + " " * (len(text) + 5), end='\r')

def matrix_effect(seconds=1):
    for _ in range(seconds * 10):
        line = ''.join(random.choice('01') for _ in range(50))
        print(f"\033[32m{line}\033[0m", end='\r')
        time.sleep(0.05)
    print()

def save_user_name(name):
    with open(CONFIG_FILE, 'w') as f:
        json.dump({"user": name}, f)

def load_user_name():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f).get("user", "Guest")
        except:
            return "Guest"
    return None

def get_user_name():
    name = load_user_name()
    if not name:
        clear()
        print(f"{CYAN}╔{'═'*50}╗")
        print(f"║  Welcome to {BOLD}Xenzo Toolkit Pro{RESET}{CYAN} v{VERSION}  ║")
        print(f"║  Created by {CREATOR:<37}║")
        print(f"║  Channel: {CHANNEL:<39}║")
        print(f"╚{'═'*50}╝{RESET}\n")
        name = input(f"{YELLOW}Enter your name: {RESET}").strip()
        if not name:
            name = "XenzoUser"
        save_user_name(name)
        print(f"{GREEN}Welcome, {BOLD}{name}{RESET}{GREEN}!{RESET}")
        time.sleep(1.5)
    return name

# ========== BANNER ==========
def banner(user):
    clear()
    matrix_effect(0.5)
    print(f"""{CYAN}
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   ██╗  ██╗███████╗███╗   ██╗███████╗ ██████╗                    ║
║   ╚██╗██╔╝██╔════╝████╗  ██║╚══███╔╝██╔═══██╗                   ║
║    ╚███╔╝ █████╗  ██╔██╗ ██║  ███╔╝ ██║   ██║                   ║
║    ██╔██╗ ██╔══╝  ██║╚██╗██║ ███╔╝  ██║   ██║                   ║
║   ██╔╝ ██╗███████╗██║ ╚████║███████╗╚██████╔╝                   ║
║   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝╚══════╝ ╚═════╝                    ║
║                                                                  ║
║           TOOLKIT PRO {VERSION} – ULTIMATE EDITION                ║
║           Created by {CREATOR} | {CHANNEL}                         ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝{RESET}""")
    print(f"{YELLOW}[!] Welcome, {BOLD}{user}{RESET}{YELLOW}! | Type 'help' for commands{RESET}\n")

# ========== TOOLS ==========
def tool_device_info():
    print(f"\n{CYAN}📱 ADVANCED DEVICE INFO{RESET}\n")
    print(f"{GREEN}┌{'─'*52}┐")
    print(f"│  OS: {os.name:<48}│")
    print(f"│  Path: {os.getcwd()[:46]:<48}│")
    print(f"│  User: {os.getenv('USER', 'Unknown'):<48}│")
    print(f"│  Termux: {'✅ Yes' if os.path.exists('/data/data/com.termux') else '❌ No':<48}│")
    print(f"│  Python: {sys.version[:30]:<48}│")
    if os.path.exists('/data/data/com.termux'):
        try:
            result = subprocess.run(['termux-battery-status'], capture_output=True, text=True, timeout=2)
            if result.returncode == 0:
                bat = json.loads(result.stdout)
                print(f"│  Battery: {bat.get('percentage', '?')}% - {bat.get('status', 'Unknown'):<37}│")
        except:
            pass
    print(f"└{'─'*52}┘{RESET}")
    press_enter()

def tool_ip_tracker():
    print(f"\n{CYAN}🌐 ADVANCED IP TRACKER{RESET}")
    ip = input(f"{YELLOW}Enter IP (or Enter for your IP): {RESET}").strip()
    try:
        if not ip:
            ip = requests.get('https://api.ipify.org').text
        r = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
        data = r.json()
        if data.get('status') == 'success':
            print(f"\n{GREEN}📍 LOCATION REPORT{RESET}")
            print(f"{CYAN}┌{'─'*52}┐")
            print(f"│  IP: {data['query']:<49}│")
            print(f"│  Country: {data['country']:<46}│")
            print(f"│  City: {data['city']:<49}│")
            print(f"│  ISP: {data['isp']:<50}│")
            print(f"│  Coordinates: {data['lat']}, {data['lon']:<38}│")
            print(f"│  Map: https://maps.google.com/?q={data['lat']},{data['lon']:<25}│")
            print(f"└{'─'*52}┘{RESET}")
        else:
            print(f"{RED}Failed to get location{RESET}")
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    press_enter()

def tool_password_gen():
    print(f"\n{CYAN}🔐 PASSWORD GENERATOR{RESET}")
    try:
        length = int(input(f"{YELLOW}Length (8-32): {RESET}") or 12)
        length = max(8, min(32, length))
    except:
        length = 12
    use_special = input(f"{YELLOW}Include special chars? (y/n): {RESET}").lower() == 'y'
    chars = string.ascii_letters + string.digits
    if use_special:
        chars += "!@#$%^&*"
    pwd = ''.join(random.choice(chars) for _ in range(length))
    print(f"\n{GREEN}🔑 Generated Password:{RESET}")
    print(f"{CYAN}╔{'═'*52}╗")
    print(f"║  {BOLD}{pwd}{RESET}{CYAN}{' ' * (52 - len(pwd))}║")
    print(f"╚{'═'*52}╝{RESET}")
    press_enter()

def tool_fake_identity():
    first = random.choice(["John","Emma","Michael","Sophia","Rahim","Fatima","Karim","Ayesha","Xenzo","NeRu"])
    last = random.choice(["Smith","Khan","Rahman","Chowdhury","Haque","Islam","NeRu"])
    domains = ["gmail.com","yahoo.com","outlook.com","protonmail.com"]
    print(f"\n{CYAN}🎭 FAKE IDENTITY GENERATOR{RESET}")
    print(f"{GREEN}┌{'─'*52}┐")
    print(f"│  Name: {first} {last:<45}│")
    print(f"│  Email: {first.lower()}.{last.lower()}@{random.choice(domains):<30}│")
    print(f"│  Phone: +8801{random.randint(10000000,99999999):<36}│")
    print(f"│  Age: {random.randint(18,70)} years{' ' * 40}│")
    print(f"└{'─'*52}┘{RESET}")
    press_enter()

def tool_ascii_art():
    print(f"\n{CYAN}🎨 ASCII ART GENERATOR{RESET}")
    text = input(f"{YELLOW}Enter text: {RESET}").upper() or "XENZO"
    print(f"\n{GREEN}🎭 YOUR ASCII ART{RESET}")
    print(f"{CYAN}╔{'═'*52}╗")
    for ch in text:
        if ch == 'X':
            print("║  █   █                                              ║")
            print("║   █ █                                               ║")
            print("║    █                                                ║")
            print("║   █ █                                               ║")
            print("║  █   █                                              ║")
        elif ch == 'E':
            print("║  █████                                              ║")
            print("║  █                                                  ║")
            print("║  █████                                              ║")
            print("║  █                                                  ║")
            print("║  █████                                              ║")
        elif ch == 'N':
            print("║  █   █                                              ║")
            print("║  ██  █                                              ║")
            print("║  █ █ █                                              ║")
            print("║  █  ██                                              ║")
            print("║  █   █                                              ║")
        elif ch == 'Z':
            print("║  █████                                              ║")
            print("║     █                                               ║")
            print("║    █                                                ║")
            print("║   █                                                 ║")
            print("║  █████                                              ║")
        elif ch == 'O':
            print("║   ███                                               ║")
            print("║  █   █                                              ║")
            print("║  █   █                                              ║")
            print("║  █   █                                              ║")
            print("║   ███                                               ║")
        else:
            print(f"║     {ch}                                                 ║")
        print("║                                                          ║")
    print(f"╚{'═'*52}╝{RESET}")
    press_enter()

def tool_website_checker():
    print(f"\n{CYAN}📊 WEBSITE STATUS CHECKER{RESET}")
    url = input(f"{YELLOW}Enter URL: {RESET}").strip()
    if not url.startswith(('http://','https://')):
        url = 'https://' + url
    try:
        start = time.time()
        r = requests.get(url, timeout=8)
        elapsed = (time.time() - start) * 1000
        status = f"{GREEN}✅ ONLINE{RESET}" if r.status_code == 200 else f"{YELLOW}⚠️ {r.status_code}{RESET}"
        print(f"\n{status}")
        print(f"   Response: {elapsed:.0f}ms")
        print(f"   Server: {r.headers.get('Server', 'Unknown')}")
    except Exception:
        print(f"\n{RED}❌ OFFLINE or unreachable{RESET}")
    press_enter()

def tool_port_scanner():
    print(f"\n{CYAN}🕵️ PORT SCANNER{RESET}")
    host = input(f"{YELLOW}Enter host (IP/domain): {RESET}").strip()
    try:
        ip = socket.gethostbyname(host)
        print(f"\n{GREEN}Scanning {ip}...{RESET}\n")
        ports = [21,22,23,25,53,80,110,143,443,445,8080,3306,3389]
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.8)
            if sock.connect_ex((ip, port)) == 0:
                print(f"{GREEN}  ✅ Port {port}: OPEN{RESET}")
            else:
                print(f"{RED}  ❌ Port {port}: CLOSED{RESET}")
            sock.close()
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    press_enter()

def tool_hash_gen():
    print(f"\n{CYAN}🔑 HASH GENERATOR{RESET}")
    text = input(f"{YELLOW}Enter text: {RESET}").strip()
    print(f"\n{GREEN}🔐 HASH VALUES:{RESET}")
    print(f"{CYAN}┌{'─'*52}┐")
    print(f"│  MD5:    {hashlib.md5(text.encode()).hexdigest()[:40]:<40}│")
    print(f"│  SHA1:   {hashlib.sha1(text.encode()).hexdigest()[:40]:<40}│")
    print(f"│  SHA256: {hashlib.sha256(text.encode()).hexdigest()[:40]:<40}│")
    print(f"└{'─'*52}┘{RESET}")
    press_enter()

def tool_guess_game():
    print(f"\n{CYAN}🎮 GUESS THE NUMBER{RESET}")
    secret = random.randint(1, 100)
    attempts = 0
    print(f"{YELLOW}I'm thinking of a number between 1-100!{RESET}\n")
    while True:
        try:
            guess = int(input(f"{CYAN}Your guess: {RESET}"))
            attempts += 1
            if guess < secret:
                print(f"{RED}📈 Too low!{RESET}\n")
            elif guess > secret:
                print(f"{RED}📉 Too high!{RESET}\n")
            else:
                print(f"\n{GREEN}🎉 CORRECT! {attempts} attempts!{RESET}")
                break
        except:
            print(f"{RED}Invalid input!{RESET}")
    press_enter()

def tool_matrix_rain():
    print(f"\n{CYAN}🌧️ MATRIX RAIN{RESET}")
    print(f"{YELLOW}Press Ctrl+C to stop{RESET}\n")
    try:
        for _ in range(45):
            line = ''.join(random.choice('01') for _ in range(60))
            print(f"{GREEN}{line}{RESET}", end='\r')
            time.sleep(0.04)
        print()
    except KeyboardInterrupt:
        print()
    press_enter()

def tool_digital_clock():
    print(f"\n{CYAN}⏰ DIGITAL CLOCK{RESET}")
    print(f"{YELLOW}Press Ctrl+C to stop{RESET}\n")
    try:
        while True:
            now = datetime.now()
            print(f"\r{GREEN}{now.strftime('%Y-%m-%d  %H:%M:%S')}{RESET}", end='')
            time.sleep(1)
    except KeyboardInterrupt:
        print()
    press_enter()

def tool_joke():
    jokes = [
        ("Why do programmers prefer dark mode?", "Because light attracts bugs! 🐛"),
        (f"What is {CREATOR}'s favorite language?", "Python! 🐍"),
        ("Why did the developer go broke?", "He used up all his cache! 💰"),
        ("What do you call a fake noodle?", "An impasta! 🍝"),
        ("Why don't scientists trust atoms?", "Because they make up everything! ⚛️"),
        (f"Why join {CHANNEL}?", "For more awesome tools! 🚀"),
    ]
    q, a = random.choice(jokes)
    print(f"\n{CYAN}😂 RANDOM JOKE{RESET}")
    print(f"{CYAN}╔{'═'*52}╗")
    print(f"║  {q:<50}║")
    print(f"║  {GREEN}{a:<50}{RESET}{CYAN}║")
    print(f"╚{'═'*52}╝{RESET}")
    press_enter()

def tool_base64():
    print(f"\n{CYAN}🔣 BASE64 ENCODE/DECODE{RESET}")
    print("1. Encode")
    print("2. Decode")
    opt = input(f"{YELLOW}Choice: {RESET}").strip()
    text = input(f"{YELLOW}Enter text: {RESET}").strip()
    try:
        if opt == '1':
            result = base64.b64encode(text.encode()).decode()
            print(f"\n{GREEN}Encoded: {result}{RESET}")
        elif opt == '2':
            result = base64.b64decode(text.encode()).decode()
            print(f"\n{GREEN}Decoded: {result}{RESET}")
        else:
            print(f"{RED}Invalid choice{RESET}")
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    press_enter()

def tool_fortune():
    fortunes = [
        "You will find a great tool today! 🚀",
        "A surprise is coming your way! 🎁",
        "Your code will run without errors! 💻",
        f"Join {CHANNEL} for more luck! 🔗",
        "Today is a good day to learn something new! 📚",
    ]
    print(f"\n{CYAN}🥠 FORTUNE COOKIE{RESET}")
    print(f"{GREEN}🔮 {random.choice(fortunes)}{RESET}")
    press_enter()

def tool_surprise():
    tools = [tool_joke, tool_fortune, tool_guess_game, tool_matrix_rain, tool_password_gen]
    print(f"\n{CYAN}🎁 SURPRISE MODE!{RESET}")
    loading_animation("Choosing a random tool", 0.6)
    random.choice(tools)()
    press_enter()

def tool_dns_lookup():
    print(f"\n{CYAN}🌐 DNS LOOKUP{RESET}")
    domain = input(f"{YELLOW}Enter domain: {RESET}").strip()
    try:
        ip = socket.gethostbyname(domain)
        print(f"\n{GREEN}Domain: {domain}{RESET}")
        print(f"{GREEN}IP: {ip}{RESET}")
    except Exception:
        print(f"{RED}Failed to resolve domain{RESET}")
    press_enter()

def tool_uuid_gen():
    import uuid
    print(f"\n{CYAN}🆔 UUID GENERATOR{RESET}")
    count = input(f"{YELLOW}How many UUIDs? (1-5): {RESET}").strip()
    try:
        count = min(5, max(1, int(count or 1)))
        print(f"\n{GREEN}Generated UUIDs:{RESET}")
        for _ in range(count):
            print(f"  {uuid.uuid4()}")
    except:
        print(f"{RED}Invalid input{RESET}")
    press_enter()

def tool_word_counter():
    print(f"\n{CYAN}📝 WORD COUNTER{RESET}")
    text = input(f"{YELLOW}Enter text: {RESET}").strip()
    words = len(text.split())
    chars = len(text)
    lines = text.count('\n') + 1
    print(f"\n{GREEN}Statistics:{RESET}")
    print(f"{CYAN}┌{'─'*52}┐")
    print(f"│  Words: {words:<48}│")
    print(f"│  Characters: {chars:<44}│")
    print(f"│  Lines: {lines:<49}│")
    print(f"└{'─'*52}┘{RESET}")
    press_enter()

def tool_about():
    print(f"\n{CYAN}📌 ABOUT XENZO TOOLKIT{RESET}")
    print(f"{GREEN}╔{'═'*52}╗")
    print(f"║  Name: Xenzo Toolkit Pro {VERSION:<19}║")
    print(f"║  Creator: {CREATOR:<47}║")
    print(f"║  Channel: {CHANNEL:<47}║")
    print(f"║  Tools: 18+ Premium Tools                          ║")
    print(f"║  Status: ✅ 100% Working                           ║")
    print(f"║  ╔{'═'*48}║")
    print(f"║  ║  Join for more amazing tools!            ║  ║")
    print(f"║  ║  {CHANNEL:<45}║  ║")
    print(f"║  ╚{'═'*48}║")
    print(f"╚{'═'*52}╝{RESET}")
    press_enter()

def tool_help():
    print(f"""
{CYAN}╔══════════════════════════════════════════════════════════╗
║  📖 XENZO TOOLKIT PRO – HELP SECTION                        ║
╠══════════════════════════════════════════════════════════╣
║  {GREEN}[1]{RESET} Device Info     {GREEN}[2]{RESET} IP Tracker          {GREEN}[3]{RESET} Password Gen{RESET}{CYAN}      ║
║  {GREEN}[4]{RESET} Fake Identity   {GREEN}[5]{RESET} ASCII Art          {GREEN}[6]{RESET} Website Check{RESET}{CYAN}      ║
║  {GREEN}[7]{RESET} Port Scanner    {GREEN}[8]{RESET} Hash Generator     {GREEN}[9]{RESET} Guess Game{RESET}{CYAN}         ║
║  {GREEN}[10]{RESET} Matrix Rain     {GREEN}[11]{RESET} Digital Clock      {GREEN}[12]{RESET} Random Joke{RESET}{CYAN}       ║
║  {GREEN}[13]{RESET} Base64 Tool     {GREEN}[14]{RESET} Fortune Cookie     {GREEN}[15]{RESET} Surprise Me{RESET}{CYAN}      ║
║  {GREEN}[16]{RESET} DNS Lookup      {GREEN}[17]{RESET} UUID Generator     {GREEN}[18]{RESET} Word Counter{RESET}{CYAN}     ║
║  {GREEN}[0]{RESET} Exit            {GREEN}[19]{RESET} About               {GREEN}[20]{RESET} Help{RESET}{CYAN}              ║
╠══════════════════════════════════════════════════════════╣
║  {YELLOW}💡 Tip: Use numbers to select tools. Enjoy!{RESET}{CYAN}               ║
╚══════════════════════════════════════════════════════════╝{RESET}
    """)
    press_enter()

# ========== MAIN MENU ==========
def main():
    user = get_user_name()
    banner(user)

    tools = {
        "1": tool_device_info, "2": tool_ip_tracker, "3": tool_password_gen,
        "4": tool_fake_identity, "5": tool_ascii_art, "6": tool_website_checker,
        "7": tool_port_scanner, "8": tool_hash_gen, "9": tool_guess_game,
        "10": tool_matrix_rain, "11": tool_digital_clock, "12": tool_joke,
        "13": tool_base64, "14": tool_fortune, "15": tool_surprise,
        "16": tool_dns_lookup, "17": tool_uuid_gen, "18": tool_word_counter,
        "19": tool_about, "20": tool_help,
    }

    while True:
        print(f"{CYAN}╔{'═'*56}╗")
        print(f"║  Xenzo Toolkit Pro {VERSION:<28}║")
        print(f"║  {CREATOR} | {CHANNEL[:35]:<35}║")
        print(f"╚{'═'*56}╝{RESET}\n")
        print(f"{YELLOW}🔧 AVAILABLE TOOLS (20 total):{RESET}\n")
        print(f"  {GREEN}[01]{RESET} Device Info     {GREEN}[02]{RESET} IP Tracker      {GREEN}[03]{RESET} Password Gen")
        print(f"  {GREEN}[04]{RESET} Fake Identity   {GREEN}[05]{RESET} ASCII Art       {GREEN}[06]{RESET} Website Check")
        print(f"  {GREEN}[07]{RESET} Port Scanner    {GREEN}[08]{RESET} Hash Gen        {GREEN}[09]{RESET} Guess Game")
        print(f"  {GREEN}[10]{RESET} Matrix Rain     {GREEN}[11]{RESET} Digital Clock   {GREEN}[12]{RESET} Random Joke")
        print(f"  {GREEN}[13]{RESET} Base64 Tool     {GREEN}[14]{RESET} Fortune Cookie  {GREEN}[15]{RESET} Surprise Me")
        print(f"  {GREEN}[16]{RESET} DNS Lookup      {GREEN}[17]{RESET} UUID Generator  {GREEN}[18]{RESET} Word Counter")
        print(f"  {GREEN}[19]{RESET} About           {GREEN}[20]{RESET} Help")
        print(f"  {RED}[0]{RESET} Exit\n")

        choice = input(f"{CYAN}Select tool: {RESET}").strip()
        if choice == '0':
            print(f"\n{GREEN}✨ Thanks for using Xenzo Toolkit Pro!{RESET}")
            print(f"{YELLOW}🔗 Join: {CHANNEL}{RESET}")
            time.sleep(2)
            break
        elif choice in tools:
            loading_animation(f"Launching", 0.5)
            clear()
            banner(user)
            tools[choice]()
        else:
            print(f"{RED}❌ Invalid choice!{RESET}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Goodbye!{RESET}")