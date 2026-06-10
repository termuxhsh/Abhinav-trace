"""
Phone Number Tracker Module
Track and gather information about phone numbers including geolocation
"""

import phonenumbers
from phonenumbers import geocoder, carrier, timezone
from colorama import Fore
import requests
from datetime import datetime

class PhoneTracker:
    """Class for tracking and analyzing phone numbers with geolocation"""
    
    def __init__(self):
        self.country_data = self.load_country_data()
    
    def load_country_data(self):
        """Load comprehensive country data"""
        return {
            'US': {
                'name': 'United States of America',
                'currency': 'USD ($)',
                'calling_code': '+1',
                'region': 'North America',
                'timezone': 'America/New_York',
                'area_codes': {
                    '201': 'New Jersey',
                    '212': 'New York',
                    '305': 'Miami',
                    '310': 'Los Angeles',
                    '415': 'San Francisco',
                    '512': 'Austin',
                    '617': 'Boston',
                    '702': 'Las Vegas',
                    '713': 'Houston',
                    '818': 'Los Angeles',
                }
            },
            'GB': {
                'name': 'United Kingdom',
                'currency': 'GBP (£)',
                'calling_code': '+44',
                'region': 'Europe',
                'timezone': 'Europe/London',
                'area_codes': {
                    '20': 'London',
                    '121': 'Birmingham',
                    '161': 'Manchester',
                    '113': 'Leeds',
                }
            },
            'IN': {
                'name': 'India',
                'currency': 'INR (₹)',
                'calling_code': '+91',
                'region': 'Asia',
                'timezone': 'Asia/Kolkata',
                'area_codes': {
                    '11': 'Delhi',
                    '22': 'Mumbai',
                    '33': 'Kolkata',
                    '40': 'Hyderabad',
                    '80': 'Bangalore',
                }
            },
            'CA': {
                'name': 'Canada',
                'currency': 'CAD ($)',
                'calling_code': '+1',
                'region': 'North America',
                'timezone': 'America/Toronto',
                'area_codes': {
                    '416': 'Toronto',
                    '604': 'Vancouver',
                    '514': 'Montreal',
                    '780': 'Edmonton',
                }
            },
            'AU': {
                'name': 'Australia',
                'currency': 'AUD ($)',
                'calling_code': '+61',
                'region': 'Oceania',
                'timezone': 'Australia/Sydney',
                'area_codes': {
                    '2': 'New South Wales',
                    '3': 'Victoria',
                    '7': 'Queensland',
                    '8': 'South Australia',
                }
            },
            'FR': {
                'name': 'France',
                'currency': 'EUR (€)',
                'calling_code': '+33',
                'region': 'Europe',
                'timezone': 'Europe/Paris',
                'area_codes': {
                    '1': 'Île-de-France',
                    '2': 'Northwest',
                    '3': 'Northeast',
                    '4': 'Southeast',
                    '5': 'Southwest',
                }
            },
            'DE': {
                'name': 'Germany',
                'currency': 'EUR (€)',
                'calling_code': '+49',
                'region': 'Europe',
                'timezone': 'Europe/Berlin',
                'area_codes': {
                    '30': 'Berlin',
                    '40': 'Hamburg',
                    '69': 'Frankfurt',
                    '89': 'Munich',
                }
            },
            'JP': {
                'name': 'Japan',
                'currency': 'JPY (¥)',
                'calling_code': '+81',
                'region': 'Asia',
                'timezone': 'Asia/Tokyo',
                'area_codes': {
                    '3': 'Tokyo',
                    '6': 'Osaka',
                    '92': 'Fukuoka',
                }
            },
            'CN': {
                'name': 'China',
                'currency': 'CNY (¥)',
                'calling_code': '+86',
                'region': 'Asia',
                'timezone': 'Asia/Shanghai',
                'area_codes': {
                    '10': 'Beijing',
                    '21': 'Shanghai',
                    '20': 'Guangzhou',
                }
            },
            'BR': {
                'name': 'Brazil',
                'currency': 'BRL (R$)',
                'calling_code': '+55',
                'region': 'South America',
                'timezone': 'America/Sao_Paulo',
                'area_codes': {
                    '11': 'São Paulo',
                    '21': 'Rio de Janeiro',
                    '31': 'Belo Horizonte',
                }
            },
            'RU': {
                'name': 'Russia',
                'currency': 'RUB (₽)',
                'calling_code': '+7',
                'region': 'Europe/Asia',
                'timezone': 'Europe/Moscow',
                'area_codes': {
                    '495': 'Moscow',
                    '812': 'Saint Petersburg',
                }
            },
            'MX': {
                'name': 'Mexico',
                'currency': 'MXN ($)',
                'calling_code': '+52',
                'region': 'North America',
                'timezone': 'America/Mexico_City',
                'area_codes': {
                    '55': 'Mexico City',
                    '33': 'Guadalajara',
                    '81': 'Monterrey',
                }
            },
        }
    
    def parse_phone_number(self, phone_number, country_code="US"):
        """Parse and validate phone number"""
        try:
            parsed = phonenumbers.parse(phone_number, country_code)
            return parsed
        except phonenumbers.NumberParseException as e:
            print(f"{Fore.RED}[!] Invalid phone number: {str(e)}")
            return None
    
    def get_phone_info(self, parsed_number):
        """Get detailed information about phone number"""
        try:
            region = phonenumbers.region_code_for_number(parsed_number)
            country_data = self.country_data.get(region, {})
            
            info = {
                'is_valid': phonenumbers.is_valid_number(parsed_number),
                'country_code': parsed_number.country_code,
                'national_number': parsed_number.national_number,
                'number_type': phonenumbers.number_type(parsed_number),
                'carrier': self.get_carrier_name(parsed_number),
                'region': region,
                'location': self.get_location_city(parsed_number),
                'timezone': self.get_timezone(parsed_number),
                'formatted': phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                'country_name': country_data.get('name', 'Unknown'),
                'currency': country_data.get('currency', 'Unknown'),
                'region_area': country_data.get('region', 'Unknown'),
                'calling_code': country_data.get('calling_code', 'Unknown'),
            }
            return info
        except Exception as e:
            print(f"{Fore.RED}[!] Error processing number: {str(e)}")
            return None
    
    def get_carrier_name(self, parsed_number):
        """Get carrier information"""
        try:
            carrier_name = carrier.name_for_number(parsed_number, "en")
            return carrier_name if carrier_name else "Not Available"
        except:
            return "Not Available"
    
    def get_location_city(self, parsed_number):
        """Get city and location information from phone number"""
        try:
            location = geocoder.description_for_number(parsed_number, "en")
            return location if location else "Not Available"
        except Exception as e:
            return "Not Available"
    
    def get_timezone(self, parsed_number):
        """Get timezone information"""
        try:
            tz_list = timezone.time_zones_for_number(parsed_number)
            return tz_list[0] if tz_list else "Not Available"
        except:
            return "Not Available"
    
    def display_phone_info(self, info, original_number):
        """Display phone number information with complete geolocation"""
        if not info:
            return
        
        print(f"\n{Fore.GREEN}╔════════════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.GREEN}║{Fore.WHITE}                    PHONE NUMBER TRACKING REPORT{Fore.GREEN}                            ║")
        print(f"{Fore.GREEN}╚════════════════════════════════════════════════════════════════════════╝{Fore.WHITE}\n")
        
        # Section 1: Basic Phone Information
        print(f"{Fore.CYAN}┌─ BASIC PHONE INFORMATION ─────────────────────────────────────────────┐")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Original Number       : {Fore.WHITE}{original_number}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Formatted Number      : {Fore.WHITE}{info['formatted']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Valid Number          : {Fore.WHITE}{'✅ Yes' if info['is_valid'] else '❌ No'}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] National Number       : {Fore.WHITE}{info['national_number']}")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}└────────────────────────────────────────────────────────────────────────┘\n")
        
        # Section 2: Geolocation Information
        print(f"{Fore.CYAN}┌─ GEOLOCATION INFORMATION ──────────────────────────────────────────────┐")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [📍] City/Location        : {Fore.WHITE}{info['location']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [🌍] Country              : {Fore.WHITE}{info['country_name']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [🗺️ ] Country Code         : {Fore.WHITE}{info['region']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [🌐] Region               : {Fore.WHITE}{info['region_area']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [🕐] Timezone             : {Fore.WHITE}{info['timezone']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [💱] Currency             : {Fore.WHITE}{info['currency']}")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}└────────────────────────────────────────────────────────────────────────┘\n")
        
        # Section 3: Carrier & Network Information
        print(f"{Fore.CYAN}┌─ CARRIER & NETWORK INFORMATION ─────────────────────────────────────────┐")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Country Code          : {Fore.WHITE}+{info['country_code']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Calling Code          : {Fore.WHITE}{info['calling_code']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [📱] Carrier/Provider     : {Fore.WHITE}{info['carrier']}")
        print(f"{Fore.CYAN}│{Fore.YELLOW} [*] Number Type           : {Fore.WHITE}{self.get_number_type_name(info['number_type'])}")
        print(f"{Fore.CYAN}│{Fore.WHITE}")
        print(f"{Fore.CYAN}└────────────────────────────────────────────────────────────────────────┘\n")
        
        # Section 4: Summary
        print(f"{Fore.GREEN}┌─ TRACKING SUMMARY ────────────────────────────────────────────────────┐")
        print(f"{Fore.GREEN}│{Fore.WHITE}")
        print(f"{Fore.GREEN}│{Fore.CYAN} ✅ Phone number tracking completed successfully!")
        print(f"{Fore.GREEN}│{Fore.CYAN} 📊 All available data has been retrieved and displayed.")
        print(f"{Fore.GREEN}│{Fore.WHITE}")
        print(f"{Fore.GREEN}└────────────────────────────────────────────────────────────────────────┘\n")
    
    def get_number_type_name(self, number_type):
        """Get readable number type name"""
        type_map = {
            0: "Fixed line (Landline)",
            1: "Mobile Phone",
            2: "Fixed-line or Mobile",
            3: "Toll-free",
            4: "Premium rate",
            5: "Shared cost",
            6: "VoIP",
            7: "Personal number",
            8: "Pager",
            9: "UAN",
            10: "Voicemail",
            11: "Unknown"
        }
        return type_map.get(number_type, "Unknown")
    
    def run(self):
        """Main execution function"""
        print(f"\n{Fore.CYAN}{'='*75}")
        print(f"{Fore.CYAN}           PHONE NUMBER TRACKER WITH COMPLETE GEOLOCATION")
        print(f"{Fore.CYAN}{'='*75}\n")
        
        phone_number = input(f"{Fore.YELLOW}[?] Enter phone number: {Fore.WHITE}")
        country = input(f"{Fore.YELLOW}[?] Enter country code (default: US): {Fore.WHITE}") or "US"
        
        if phone_number.strip():
            print(f"{Fore.CYAN}\n[*] Processing phone number...{Fore.WHITE}")
            print(f"{Fore.CYAN}[*] Analyzing number format...")
            print(f"{Fore.CYAN}[*] Retrieving geolocation data...")
            print(f"{Fore.CYAN}[*] Fetching carrier information...{Fore.WHITE}\n")
            
            parsed = self.parse_phone_number(phone_number.strip(), country.upper())
            if parsed:
                info = self.get_phone_info(parsed)
                self.display_phone_info(info, phone_number.strip())
        else:
            print(f"{Fore.RED}[!] No phone number provided")
