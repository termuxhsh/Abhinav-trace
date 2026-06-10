"""
Show IP Module
Display your current public IP address and location
"""

import requests
from colorama import Fore

class ShowIP:
    """Class for showing your public IP address"""
    
    def __init__(self):
        self.api_url = "https://api.ipify.org?format=json"
        self.geo_api = "https://ipapi.co/{ip}/json/"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10) AppleWebKit/537.36'
        }
    
    def get_public_ip(self):
        """Get your public IP address"""
        try:
            response = requests.get(self.api_url, timeout=10)
            if response.status_code == 200:
                return response.json().get('ip')
        except Exception as e:
            print(f"{Fore.RED}[!] Error fetching IP: {str(e)}")
        return None
    
    def get_location_info(self, ip_address):
        """Get location information for your IP"""
        try:
            response = requests.get(
                self.geo_api.format(ip=ip_address),
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"{Fore.RED}[!] Error fetching location: {str(e)}")
        return None
    
    def display_ip_info(self, ip, data):
        """Display IP and location information"""
        print(f"\n{Fore.GREEN}╔════════════════════════════════════════════════════╗")
        print(f"{Fore.GREEN}║{Fore.WHITE}         YOUR IP INFORMATION{Fore.GREEN}                       ║")
        print(f"{Fore.GREEN}╚════════════════════════════════════════════════════╝\n")
        
        print(f"{Fore.YELLOW}[*] Public IP Address: {Fore.WHITE}{ip}\n")
        
        if data:
            info_items = [
                ("Country", "country_name"),
                ("City", "city"),
                ("Region", "region"),
                ("Latitude", "latitude"),
                ("Longitude", "longitude"),
                ("ISP", "org"),
                ("Timezone", "timezone"),
            ]
            
            for label, key in info_items:
                value = data.get(key, "N/A")
                print(f"{Fore.YELLOW}[*] {label}: {Fore.WHITE}{value}")
    
    def run(self):
        """Main execution function"""
        print(f"\n{Fore.CYAN}{'='*50}")
        print(f"{Fore.CYAN}          SHOW YOUR IP")
        print(f"{Fore.CYAN}{'='*50}\n")
        
        print(f"{Fore.CYAN}[*] Fetching your public IP address...")
        ip = self.get_public_ip()
        
        if ip:
            print(f"{Fore.CYAN}[*] Getting location information...")
            data = self.get_location_info(ip)
            self.display_ip_info(ip, data)
        else:
            print(f"{Fore.RED}[!] Could not retrieve your IP address")
