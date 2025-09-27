# main.py
# Qaifa: Linux Pentest Otomasyon Kiti

import subprocess
import os
import time
# tools.py dosyasındaki TOOL_LIST'i içe aktarır
from tools import TOOL_LIST 

# ===============================================
# A) Terminal ve Kurulum Fonksiyonları
# ===============================================

def clear_screen():
    """Terminali temizler."""
    os.system('clear')

def show_ascii_art(filename="Qaifa_ascii.txt", duration=3):
    clear_screen()
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            print(f.read())
    except FileNotFoundError:
        print("❌ Hata: ASCII Art dosyası bulunamadı. (Qaifa_ascii.txt)")
    
    time.sleep(duration)
    clear_screen()

def run_command(command, cwd=None):
    try:
        proc = subprocess.Popen(command, shell=True, cwd=cwd) 
        proc.wait() 
    except Exception as e:
        print(f"❌ Komut çalıştırılırken bir hata oluştu: {e}")

def check_is_installed(run_cmd):
    try:
        command_name = run_cmd.split()[0]
        # Komutun varlığını hızlıca kontrol etmek için '-h' (help) bayrağını deneriz
        subprocess.run([command_name, '-h'], capture_output=True, check=True, timeout=5)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, TimeoutError, ValueError):
        return False

def install_tool(tool_data):
    tool_name = tool_data['name']
    print(f"\n--- {tool_name} Kuruluyor... (sudo şifreniz istenebilir..) ---")
    
    for cmd in tool_data['install_cmds']:
        print(f"-> Çalıştırılıyor: {cmd}")
        try:
            # check=True ile komut başarısız olursa hata fırlatırız.
            subprocess.run(cmd, shell=True, check=True, cwd=os.getcwd(), universal_newlines=True) 
            print(f"✅ Başarılı: {cmd}")
        except subprocess.CalledProcessError as e:
            print(f"❌ KURULUM BAŞARISIZ OLDU: {cmd}")
            print(f"Hata detayı: {e}")
            return False
            
    return True

def run_tool(tool_data):
    tool_name = tool_data['name']
    run_cmd = tool_data['run_cmd']
    print(f"\n--- {tool_name} Çalıştırılıyor. Çıkmak için aracı kapatın. ---")
    print(f"Çalıştırılan komut: {run_cmd}")
    run_command(run_cmd)

# ===============================================
# B) Menü ve Ana Döngü Fonksiyonları
# ===============================================

def display_menu(tools):
    categories = {}
    for key, tool in tools.items():
        cat = tool["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append((key, tool))

    print("\n" + "="*50)
    print("         QAİFA: LİNUX PENTEST OTOMASYON KİTİ")
    print("="*50)
    
    for category_name, tool_list in categories.items():
        print(f"\n--- {category_name.upper()} ---")
        for key, tool in tool_list:
            is_installed = check_is_installed(tool['run_cmd'])
            status = "YÜKLÜ" if is_installed else "YÜKLÜ DEĞİL" 
            # Terminal rengi kodları (görsel efekt için)
            status_color = "\033[92m" if is_installed else "\033[91m" 
            reset_color = "\033[0m"
            print(f"[{key}] {tool['name']} ({status_color}Durum: {status}{reset_color})")

    print("\n[99] Çıkış")
    choice = input("\nSelam, calistirmak istediginiz araci secin.. : ")
    return choice

def main():
    show_ascii_art() 

    while True:
        choice = display_menu(TOOL_LIST)
        
        if choice == '99':
            print("\nQaifa kapatılıyor. Güvenlik testlerinde başarılar!")
            break

        if choice.isdigit() and int(choice) in TOOL_LIST:
            tool_id = int(choice)
            tool_data = TOOL_LIST[tool_id]
            
            is_installed = check_is_installed(tool_data['run_cmd'])

            if not is_installed:
                print(f"\n-> {tool_data['name']} şu anda sisteminizde yüklü değil.")
                # Kurulum yap
                if install_tool(tool_data):
                    print(f"\n✅ {tool_data['name']} başarıyla kuruldu.")
                    run_tool(tool_data)
                else:
                    print("\nKurulum hatası nedeniyle araç çalıştırılamadı.")
                    input("\nDevam etmek için ENTER tuşuna basın...")
                    clear_screen()
                    continue
            else:
                # Zaten yüklüyse direkt çalıştır
                run_tool(tool_data)
            
        else:
            print("\nGeçersiz seçim. Lütfen menüdeki bir numarayı girin.")
            input("\nDevam etmek için ENTER tuşuna basın...")
            clear_screen()

if __name__ == "__main__":
    if os.name == 'posix': # Linux sistem kontrolü
        main()
    else:
        print("❌ Bu araç sadece Linux tabanlı sistemler için tasarlanmıştır (Kali, Ubuntu, vb.).")
