# tools.py
# Bu dosya, Qaifa menüsündeki tüm araçların veri yapısını tanımlar.

TOOL_LIST = {
    # KATEGORI I: BILGI TOPLAMA (INFORMATION GATHERING)
    1: {
        "name": "The Harvester",
        "category": "Bilgi Toplama",
        "install_cmds": ["sudo apt update", "sudo apt install theharvester -y"],
        "run_cmd": "theharvester"
    },
    2: {
        "name": "Nmap (Network Mapper)",
        "category": "Bilgi Toplama",
        "install_cmds": ["sudo apt update", "sudo apt install nmap -y"],
        "run_cmd": "nmap"
    },
    3: {
        "name": "Sublist3r",
        "category": "Bilgi Toplama",
        "install_cmds": [
            "sudo apt update",
            "sudo apt install git python3 python3-pip -y",
            "git clone https://github.com/aboul3la/Sublist3r.git Sublist3r_tool",
            "pip3 install -r Sublist3r_tool/requirements.txt"
        ],
        "run_cmd": "python3 Sublist3r_tool/sublist3r.py"
    },
    4: {
        "name": "Recon-ng",
        "category": "Bilgi Toplama",
        "install_cmds": ["sudo apt update", "sudo apt install recon-ng -y"],
        "run_cmd": "recon-ng"
    },
    5: {
        "name": "Amass",
        "category": "Bilgi Toplama",
        "install_cmds": ["sudo apt update", "sudo apt install amass -y"],
        "run_cmd": "amass"
    },
    
    # KATEGORI II: ZAFIYET ANALIZI (VULNERABILITY ANALYSIS)
    6: {
        "name": "Wapiti",
        "category": "Zafiyet Analizi",
        "install_cmds": ["sudo apt update", "sudo apt install wapiti -y"],
        "run_cmd": "wapiti"
    },
    7: {
        "name": "SQLMap",
        "category": "Zafiyet Analizi",
        "install_cmds": [
            "sudo apt update",
            "sudo apt install git python3 -y",
            "git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap_tool"
        ],
        "run_cmd": "python3 sqlmap_tool/sqlmap.py"
    },
    8: {
        "name": "Nikto",
        "category": "Zafiyet Analizi",
        "install_cmds": ["sudo apt update", "sudo apt install nikto -y"],
        "run_cmd": "nikto"
    },
    9: {
        "name": "GoBuster (Dirb alternatifi)",
        "category": "Zafiyet Analizi",
        "install_cmds": ["sudo apt update", "sudo apt install gobuster -y"],
        "run_cmd": "gobuster"
    },
    10: {
        "name": "Arachni",
        "category": "Zafiyet Analizi",
        "install_cmds": ["sudo apt update", "sudo apt install arachni -y"],
        "run_cmd": "arachni"
    },

    # KATEGORI III: SOMURU/POST-SOMURU (EXPLOITATION / POST-EXPLOITATION)
    11: {
        "name": "Metasploit Framework",
        "category": "Sömürü/Post-Sömürü",
        "install_cmds": [
            "curl https://raw.githubusercontent.com/rapid7/metasploit-framework/master/msfinstall > msfinstall",
            "chmod +x msfinstall",
            "./msfinstall" 
        ],
        "run_cmd": "msfconsole"
    },
    12: {
        "name": "Hashcat",
        "category": "Sömürü/Post-Sömürü",
        "install_cmds": ["sudo apt update", "sudo apt install hashcat -y"],
        "run_cmd": "hashcat"
    },
    13: {
        "name": "Hydra",
        "category": "Sömürü/Post-Sömürü",
        "install_cmds": ["sudo apt update", "sudo apt install hydra -y"],
        "run_cmd": "hydra"
    },
    14: {
        "name": "BloodHound",
        "category": "Sömürü/Post-Sömürü",
        "install_cmds": ["sudo apt update", "sudo apt install bloodhound -y"],
        "run_cmd": "bloodhound"
    },
    15: {
        "name": "Wireshark",
        "category": "Sömürü/Post-Sömürü",
        "install_cmds": ["sudo apt update", "sudo apt install wireshark -y"],
        "run_cmd": "wireshark"
    },
}
