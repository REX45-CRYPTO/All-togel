import os
import sys
from colorama import Fore, Back, Style, init

# Initialize colorama
init(autoreset=True)

# Data dari tabel
angka_ikut_data = {
    "01": "2450", "02": "1247", "03": "2450", "04": "3894", "05": "6701",
    "06": "2567", "07": "1269", "08": "3801", "09": "1269", "10": "3469",
    "11": "1269", "12": "4579", "13": "2450", "14": "4579", "15": "2567",
    "16": "2567", "17": "3807", "18": "6701", "19": "3469", "20": "1269",
    "21": "4579", "22": "3894", "23": "3890", "24": "1247", "25": "3807",
    "26": "4579", "27": "6701", "28": "2567", "29": "6701", "30": "2450",
    "31": "3804", "32": "3895", "33": "3469", "34": "3469", "35": "1247",
    "36": "1247", "37": "2567", "38": "6701", "39": "3806", "40": "1247",
    "41": "4579", "42": "3469", "43": "4579", "44": "3891", "45": "1269",
    "46": "3891", "47": "2450", "48": "6701", "49": "2450", "50": "2567",
    "51": "6701", "52": "3897", "53": "6701", "54": "3809", "55": "1269",
    "56": "1247", "57": "2567", "58": "4579", "59": "2567", "60": "2450",
    "61": "2567", "62": "3469", "63": "6701", "64": "3469", "65": "1247",
    "66": "1247", "67": "4579", "68": "1269", "69": "2450", "70": "2567",
    "71": "3469", "72": "3809", "73": "3801", "74": "3892", "75": "4579",
    "76": "3469", "77": "1269", "78": "1247", "79": "1269", "80": "6701",
    "81": "4579", "82": "3801", "83": "2450", "84": "2450", "85": "3895",
    "86": "3896", "87": "1247", "88": "1269", "89": "4579", "90": "3891",
    "91": "3469", "92": "2450", "93": "3469", "94": "3805", "95": "2567",
    "96": "3806", "97": "1580", "98": "1269", "99": "6701", "00": "1247"
}

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print application header"""
    print(f"{Fore.CYAN}{Style.BRIGHT}=" * 60)
    print(f"{Fore.YELLOW}{Style.BRIGHT}          PROGRAM ANGKA IKUT 2D")
    print(f"{Fore.CYAN}{Style.BRIGHT}=" * 60)
    print()

def print_help():
    """Print help information"""
    print(f"{Fore.GREEN}{Style.BRIGHT}Cara penggunaan:")
    print(f"{Fore.WHITE}  - Masukkan angka 2D (00-99) untuk mencari angka ikutnya")
    print(f"  - Ketik {Fore.YELLOW}'tabel'{Fore.WHITE} untuk menampilkan semua data")
    print(f"  - Ketik {Fore.YELLOW}'help'{Fore.WHITE} untuk menampilkan bantuan ini")
    print(f"  - Ketik {Fore.YELLOW}'exit'{Fore.WHITE} atau {Fore.YELLOW}'quit'{Fore.WHITE} untuk keluar")
    print()

def print_all_data():
    """Print all data in a formatted table"""
    print(f"\n{Fore.MAGENTA}{Style.BRIGHT}TABEL LENGKAP ANGKA IKUT 2D")
    print(f"{Fore.CYAN}{'-' * 60}")
    
    # Print header
    print(f"{Fore.YELLOW}{'2D':<5} {'Angka Ikut':<10} {'│'} {'2D':<5} {'Angka Ikut':<10} {'│'} {'2D':<5} {'Angka Ikut':<10} {'│'} {'2D':<5} {'Angka Ikut':<10}")
    print(f"{Fore.CYAN}{'-' * 60}")
    
    # Print data in 4 columns
    keys = sorted(angka_ikut_data.keys(), key=lambda x: int(x) if x != "00" else 0)
    for i in range(0, len(keys), 4):
        row = []
        for j in range(4):
            if i + j < len(keys):
                key = keys[i + j]
                row.append(f"{Fore.WHITE}{key:<5} {Fore.GREEN}{angka_ikut_data[key]:<10}")
            else:
                row.append(f"{'':<16}")
        
        print(f"{row[0]} {Fore.CYAN}│ {row[1]} {Fore.CYAN}│ {row[2]} {Fore.CYAN}│ {row[3]}")
    
    print(f"{Fore.CYAN}{'-' * 60}\n")

def find_angka_ikut(angka_2d):
    """Find angka ikut for given 2D number"""
    # Normalize input
    angka_2d = angka_2d.zfill(2)
    
    if angka_2d in angka_ikut_data:
        angka_ikut = angka_ikut_data[angka_2d]
        print(f"\n{Fore.GREEN}{Style.BRIGHT}Hasil pencarian:")
        print(f"{Fore.CYAN}{'=' * 30}")
        print(f"{Fore.YELLOW}Angka 2D    : {Fore.WHITE}{angka_2d}")
        print(f"{Fore.YELLOW}Angka Ikut  : {Fore.GREEN}{angka_ikut}")
        print(f"{Fore.CYAN}{'=' * 30}")
        
        # Print explanation
        print(f"\n{Fore.WHITE}Untuk angka 2D {Fore.YELLOW}{angka_2d}{Fore.WHITE}, angka yang akan naik adalah:")
        for digit in angka_ikut:
            print(f"  - {Fore.GREEN}{digit}")
    else:
        print(f"\n{Fore.RED}Error: Angka 2D {angka_2d} tidak ditemukan dalam database!")
        print(f"{Fore.WHITE}Pastikan memasukkan angka antara 00-99.")

def main():
    """Main application function"""
    clear_screen()
    print_header()
    print_help()
    
    while True:
        try:
            user_input = input(f"\n{Fore.YELLOW}Masukkan angka 2D (00-99) atau perintah: {Fore.WHITE}").strip().lower()
            
            if user_input in ['exit', 'quit', 'x', 'q']:
                print(f"\n{Fore.CYAN}Terima kasih telah menggunakan program ini!")
                break
            elif user_input == 'help':
                print_help()
            elif user_input == 'tabel':
                print_all_data()
            elif user_input.isdigit() and len(user_input) <= 2:
                find_angka_ikut(user_input)
            else:
                print(f"{Fore.RED}Input tidak valid! Silakan masukkan angka 2D (00-99) atau ketik 'help' untuk bantuan.")
                
        except KeyboardInterrupt:
            print(f"\n\n{Fore.CYAN}Program dihentikan oleh pengguna. Sampai jumpa!")
            break
        except Exception as e:
            print(f"{Fore.RED}Terjadi error: {str(e)}")

if __name__ == "__main__":
    # Check if colorama is installed
    try:
        import colorama
    except ImportError:
        print("Package 'colorama' diperlukan untuk menjalankan program ini.")
        print("Install dengan: pip install colorama")
        sys.exit(1)
    
    main()
