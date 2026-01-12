import time
import wmi

# VID connus pour chaque chipset
VENDORS = {
    "0E8D": "MTK (MediaTek)",
    "1782": "SPD / Unisoc (Spreadtrum)",
    "05C6": "Qualcomm"
}

def check_usb_devices():
    """
    Vérifie les périphériques USB connectés sous Windows
    Retourne le nom du chipset si trouvé, sinon None
    """
    c = wmi.WMI()
    for usb in c.Win32_PnPEntity():
        if not usb.DeviceID:
            continue

        device_id = usb.DeviceID.upper()
        for vid, name in VENDORS.items():
            if f"VID_{vid}" in device_id:
                return {
                    "chipset": name,
                    "device_name": usb.Name,
                    "device_id": usb.DeviceID
                }
    return None


def wait_for_device():
    print("En attente du branchement d'un téléphone...")
    while True:
        result = check_usb_devices()
        if result:
            print("📱 Téléphone détecté")
            print(f"   Chipset     : {result['chipset']}")
            print(f"   Nom         : {result['device_name']}")
            print(f"   Device ID   : {result['device_id']}")
            break
        time.sleep(1)


if __name__ == "__main__":
    wait_for_device()
