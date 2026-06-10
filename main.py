#!/usr/bin/env python3
"""
Abhinav-trace - OSINT Tool for Termux
A powerful information gathering and tracking tool
"""

import sys
import os
from colorama import Fore, Back, Style, init

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# Add modules to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))

from modules.ip_tracker import IPTracker
from modules.show_ip import ShowIP
from modules.phone_tracker import PhoneTracker
from modules.username_tracker import UsernameTracker
from modules.signal_jammer import SignalJammer
from modules.wifi_cracker import WiFiSecurityTester

def print_banner():
    """Print the Abhinav-trace banner"""
    banner = f"""{Fore.YELLOW}
    ██████████  ██████  ██  ██  ███████  ██████  ██  ██  
    ██      ██    ██  ██ ██ ██  ██      ██    ██ ██  ██  
    ██████  ██    ██████  ███████  ██████    ██ ██  ██  
    ██      ██    ██ ██  ██ ██      ██      ██████  █████  ██  
    ██████████  ██    ██  ██  ███████  ██    ██ ██  ██  

    {Fore.CYAN}TRACE{Fore.WHITE}
    
    {Fore.GREEN}POWERFUL OSINT INTELLIGENCE TOOL v1.0.0{Fore.WHITE}
    {Fore.GREEN}IP • Phone • Username • Signal Jammer • WiFi Cracker{Fore.WHITE}
    {Fore.CYAN}by abhinavshiva36-hue{Fore.WHITE}
    """
    print(banner)

def print_menu():
    """Print the main menu"""
    menu = f"""
    {Fore.CYAN}┌── SELECT TRACKING OPTION ──────────────────┐{Fore.WHITE}
    
    {Fore.GREEN}[1]{Fore.WHITE} 🟢 IP Address Tracker
    {Fore.GREEN}[2]{Fore.WHITE} 📱 Phone Number Tracker
    {Fore.GREEN}[3]{Fore.WHITE} 👤 Username Tracker
    {Fore.GREEN}[4]{Fore.WHITE} 🔍 Reverse IP Lookup
    {Fore.RED}[5]{Fore.WHITE} 📓 Signal Jammer (Bluetooth & WiFi)
    {Fore.RED}[6]{Fore.WHITE} 🔓 WiFi Security Tester (Password Cracker)
    {Fore.RED}[0]{Fore.WHITE} ❌ Exit
    
    {Fore.CYAN}└────────────────────────────────────────────────────┘{Fore.WHITE}
    """
    print(menu)

def get_user_choice():
    """Get user input and validate choice"""
    try:
        choice = input(f"{Fore.YELLOW}Select option: {Fore.CYAN}").strip()
        return choice
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}")
        return None

def handle_choice(choice):
    """Handle user choice and execute corresponding tool"""
    if choice == '1':
        print(f"\n{Fore.CYAN}[*] Launching IP Tracker...")
        tracker = IPTracker()
        tracker.run()
    
    elif choice == '2':
        print(f"\n{Fore.CYAN}[*] Launching Phone Number Tracker...")
        phone_tracker = PhoneTracker()
        phone_tracker.run()
    
    elif choice == '3':
        print(f"\n{Fore.CYAN}[*] Launching Username Tracker...")
        username_tracker = UsernameTracker()
        username_tracker.run()
    
    elif choice == '4':
        print(f"\n{Fore.CYAN}[*] Launching Reverse IP Lookup...")
        from modules.reverse_ip import ReverseIPLookup
        reverse_ip = ReverseIPLookup()
        reverse_ip.run()
    
    elif choice == '5':
        print(f"\n{Fore.RED}[!] LAUNCHING SIGNAL JAMMER...")
        print(f"{Fore.RED}[!] WARNING: This tool will jam nearby Bluetooth and WiFi devices!\n")
        jammer = SignalJammer()
        jammer.run()
    
    elif choice == '6':
        print(f"\n{Fore.RED}[!] LAUNCHING WiFi SECURITY TESTER...")
        print(f"{Fore.RED}[!] WARNING: Password cracking tool - Use only on YOUR networks!\n")
        wifi_tester = WiFiSecurityTester()
        wifi_tester.run()
    
    elif choice == '0':
        print(f"\n{Fore.RED}{'='*50}")
        print(f"{Fore.RED}[*] Thank you for using ABHINAV TRACKER!")
        print(f"{Fore.RED}{'='*50}\n")
        sys.exit(0)
    
    else:
        print(f"{Fore.RED}[!] Invalid option. Please try again.")

def main():
    """Main function - Entry point of the application"""
    try:
        while True:
            # Clear screen (works on most terminals)
            os.system('clear' if os.name == 'posix' else 'cls')
            
            # Print banner and menu
            print_banner()
            print_menu()
            
            # Get user choice
            choice = get_user_choice()
            
            if choice:
                handle_choice(choice)
                if choice not in ['0']:
                    input(f"\n{Fore.YELLOW}[*] Press Enter to continue...")
    
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Application interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}[!] Fatal error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
