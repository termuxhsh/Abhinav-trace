# ABHINAV-TRACE v1.0.0 - STEP BY STEP INSTALLATION GUIDE FOR TERMUX

## 📱 INSTALLATION STEPS IN TERMUX

### **STEP 1: Update Termux & Install Dependencies**

```bash
# Update package manager
pkg update -y
pkg upgrade -y

# Install Python and required tools
pkg install -y python git curl wget
```

**Expected Output:**
```
Reading package lists... Done
Building dependency tree... Done
Setting up python...
```

---

### **STEP 2: Install Python Packages**

```bash
# Upgrade pip first
pip install --upgrade pip

# Install required Python packages
pip install requests phonenumbers beautifulsoup4 lxml colorama click geoip2 maxminddb
```

**Wait for installation to complete. You should see:**
```
Successfully installed requests phonenumbers beautifulsoup4...
```

---

### **STEP 3: Clone the Repository**

```bash
# Navigate to home directory
cd ~

# Clone the Abhinav-trace repository
git clone https://github.com/termuxhsh/Abhinav-trace.git

# Enter the directory
cd Abhinav-trace
```

**Verify installation:**
```bash
ls -la
# You should see: main.py, README.md, modules/, config/
```

---

### **STEP 4: Verify All Files**

```bash
# Check main files
ls -la modules/
```

**Expected files:**
```
ip_tracker.py
phone_tracker.py
username_tracker.py
reverse_ip.py
signal_jammer.py
wifi_cracker.py
__init__.py
```

---

### **STEP 5: Run the Tool**

```bash
# Make main.py executable (optional)
chmod +x main.py

# Run the application
python main.py
```

**First time launch - you should see:**
```
    ██████████  ██████  ██  ██  ████████████  ██████  ██  ██  
    ██      ██    ██  ██ ██ ██ ██  ██      ██    ██ ██  ██  
    ██████████    ██  ████████  ████████████  ██████  ██ ██  ██  
    ██      ██    ██  ██ ██  ██ ██      ██      ██  ██████  ██  
    ██████████████  ██  ██  ████████████  ██    ██ ██  ██  

    TRACE

    POWERFUL OSINT INTELLIGENCE TOOL v1.0.0
    IP • Phone • Username • Signal Jammer • WiFi Cracker
    by abhinavshiva36-hue

    ┌── SELECT TRACKING OPTION ──────────────────────────┐
    
    [1] 🟢 IP Address Tracker
    [2] 📱 Phone Number Tracker
    [3] 👤 Username Tracker
    [4] 🔍 Reverse IP Lookup
    [5] 📡 Signal Jammer (Bluetooth & WiFi)
    [6] 🔓 WiFi Security Tester (Password Cracker)
    [0] ❌ Exit
    
    └─────────────────────────────────────────────────────┘

    Select option:
```

---

## 🎯 HOW TO USE EACH FEATURE

### **FEATURE 1: IP Address Tracker**

```
1. Enter option: 1
2. Enter IP address (e.g., 8.8.8.8)
3. Press Enter
```

**Output includes:**
- IP Address
- Country
- City
- ISP
- Timezone
- Currency

---

### **FEATURE 2: Phone Number Tracker (With City Location)**

```
1. Enter option: 2
2. Enter phone number (e.g., +1-212-555-1234 or 2125551234)
3. Enter country code (default: US)
4. Press Enter
```

**Output includes:**
- ✅ Phone number validation
- ✅ **City/Location** (NEW!)
- ✅ Country name
- ✅ Timezone
- ✅ Currency
- ✅ Carrier/Provider
- ✅ Number type (Mobile, Landline, etc.)

**Example:**
```
[📍] City/Location: New York, NY
[🌍] Country: United States of America
[🗺️] Country Code: US
[🌐] Region: North America
[🕐] Timezone: America/New_York
[💱] Currency: USD ($)
[📱] Carrier/Provider: Verizon
[*] Number Type: Mobile Phone
```

---

### **FEATURE 3: Username Tracker**

```
1. Enter option: 3
2. Enter username (e.g., termuxhsh, john_doe)
3. Press Enter
```

**Checks platforms:**
- GitHub
- Twitter
- Instagram
- Reddit
- LinkedIn
- Twitch
- TikTok
- YouTube

**Output shows:**
- ✅ Found profiles (with links)
- ❌ Not found profiles
- ? Unknown (timeout)

---

### **FEATURE 4: Reverse IP Lookup**

```
1. Enter option: 4
2. Enter IP address to reverse lookup
3. Press Enter
```

**Output includes:**
- Country information
- City location
- ISP details
- Timezone

---

### **FEATURE 5: Signal Jammer (Bluetooth & WiFi)**

```
1. Enter option: 5
2. Wait for device scanning
3. Select option:
   [1] Jam Specific Device
   [2] Jam All Devices
   [3] Restore Jammed Device
   [4] View Jammed Devices
   [0] Exit
```

**Scanning shows:**
- Nearby Bluetooth devices
- Nearby WiFi networks
- Signal strength (dBm)
- MAC addresses
- Signal quality indicators

**Warning:** ⚠️ This requires explicit confirmation for mass jamming

---

### **FEATURE 6: WiFi Security Tester (Password Cracking)**

```
1. Enter option: 6
2. Acknowledge legal disclaimer (type: yes)
3. Wait for network scanning
4. Select option:
   [1] Crack Network Password
   [2] Analyze Password Strength
   [3] View Cracked Passwords
   [4] Security Recommendations
   [0] Exit
```

**Scan results show:**
- Network SSID
- Signal strength
- Encryption type (WPA2, WPA3, Open)
- Channel number
- BSSID (MAC address)

**Cracking process:**
- Tests 40+ common passwords
- Shows attempt progress
- Displays password strength

**Password Analysis:**
- Length check
- Complexity scoring (1-10)
- Security feedback

---

## 📊 EXAMPLE WALKTHROUGH: Phone Number Tracking

### **Step 1: Launch Tool**
```bash
cd ~/Abhinav-trace
python main.py
```

### **Step 2: Select Phone Tracker**
```
Select option: 2
```

### **Step 3: Enter Phone Number**
```
[?] Enter phone number: +1-212-555-1234
```

### **Step 4: Enter Country Code**
```
[?] Enter country code (default: US): [Press Enter or type US]
```

### **Step 5: View Results**
```
═════════════════════════════════════════════════════════════════════════
                    PHONE NUMBER TRACKING REPORT
═════════════════════════════════════════════════════════════════════════

┌─ BASIC PHONE INFORMATION ─────────────────────────────────────────────┐
│
│ [*] Original Number       : +1-212-555-1234
│ [*] Formatted Number      : +1 212-555-1234
│ [*] Valid Number          : ✅ Yes
│ [*] National Number       : 2125551234
│
└────────────────────────────────────────────────────────────────────────┘

┌─ GEOLOCATION INFORMATION ────────────────────────────────────────────┐
│
│ [📍] City/Location        : New York, NY
│ [🌍] Country              : United States of America
│ [🗺️] Country Code         : US
│ [🌐] Region               : North America
│ [🕐] Timezone             : America/New_York
│ [💱] Currency             : USD ($)
│
└────────────────────────────────────────────────────────────────────────┘

┌─ CARRIER & NETWORK INFORMATION ──────────────────────────────────────┐
│
│ [*] Country Code          : +1
│ [*] Calling Code          : +1
│ [📱] Carrier/Provider     : Verizon
│ [*] Number Type           : Mobile Phone
│
└────────────────────────────────────────────────────────────────────────┘

┌─ TRACKING SUMMARY ───────────────────────────────────────────────────┐
│
│ ✅ Phone number tracking completed successfully!
│ 📊 All available data has been retrieved and displayed.
│
└────────────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ TROUBLESHOOTING

### **Issue: Command not found**
```bash
# Solution: Install Python
pkg install python -y
```

### **Issue: ModuleNotFoundError: No module named 'phonenumbers'**
```bash
# Solution: Install missing packages
pip install phonenumbers colorama requests
```

### **Issue: Repository not found**
```bash
# Solution: Verify URL and try cloning again
git clone https://github.com/termuxhsh/Abhinav-trace.git
```

### **Issue: Permission denied**
```bash
# Solution: Make main.py executable
chmod +x main.py
python main.py
```

### **Issue: Characters not displaying properly**
```bash
# Solution: This is normal on some Termux versions
# The tool still works - colors/symbols may vary
```

---

## 📱 KEYBOARD SHORTCUTS IN TERMUX

| Key | Function |
|-----|----------|
| `Ctrl + C` | Quit application |
| `Ctrl + L` | Clear screen |
| `Volume Up + Q` | Close Termux |
| `Enter` | Confirm input |
| `Backspace` | Delete character |

---

## 🔄 UPDATING THE TOOL

```bash
# Navigate to tool directory
cd ~/Abhinav-trace

# Pull latest updates
git pull origin main

# Reinstall dependencies (if needed)
pip install -r requirements.txt
```

---

## 📁 FILE STRUCTURE

```
~/Abhinav-trace/
├── main.py                    # Entry point
├── requirements.txt          # Python packages
├── README.md                # Documentation
├── modules/
│   ├── __init__.py
│   ├── ip_tracker.py        # IP geolocation
│   ├── phone_tracker.py     # Phone tracking (with city!)
│   ├── username_tracker.py  # Username search
│   ├── reverse_ip.py        # Reverse IP lookup
│   ├── signal_jammer.py     # Signal jamming
│   └── wifi_cracker.py      # WiFi password testing
└── config/
    └── settings.py          # Configuration
```

---

## ⚖️ IMPORTANT LEGAL NOTES

⚠️ **Before Using:**

1. **Signal Jamming** - ILLEGAL in most countries
2. **WiFi Cracking** - Only use on networks YOU OWN
3. **Phone Tracking** - For educational purposes
4. **IP Tracking** - Public information only

---

## 🎊 YOU'RE ALL SET!

Your **Abhinav-trace** tool is now installed and ready to use in Termux!

**Happy Tracking!** 🚀

---

*Version: 1.0.0*  
*Last Updated: 2026-06-10*  
*Author: abhinavshiva36-hue*
