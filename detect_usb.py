import os
import time

# VID connus pour chaque chipset
VENDORS = {
    "0e8d": "MTK (MediaTek)",
    "1782": "SPD / Unisoc (Spreadtrum)",
    "05c6": "Qualcomm"
}

def check_usb_devices():
    """Retourne le nom du chipset si un périphérique connu est connecté, sinon None"""
    base = "/sys/bus/usb/devices"
    for dev in os.listdir(base):
        idVendor = os.path.join(base, dev, "idVendor")
        if os.path.exists(idVendor):
            with open(idVendor) as f:
                vid = f.read().strip().lower()
            if vid in VENDORS:
                return VENDORS[vid]
    return None

def wait_for_device():
    print("En attente du branchement d'un téléphone...")
    while True:
        result = check_usb_devices()
        if result:
            print(f"Téléphone détecté : {result}")
            break
        time.sleep(1)  # pause 1 seconde avant de re-vérifier

if __name__ == "__main__":
    wait_for_device()
