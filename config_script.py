"""
config_script.py – Fix switch konfigurációs szkript
====================================================
ITT SZERKESZD A BEÁLLÍTÁSOKAT!
"""

from netmiko import ConnectHandler
from netmiko.exceptions import NetMikoAuthenticationException, NetMikoTimeoutException

# ══════════════════════════════════════════════════
#  ESZKÖZ ADATOK – IDE ÍRD A SAJÁT ADATOKAT
# ══════════════════════════════════════════════════

DEVICE = {
    'device_type': 'cisco_ios',   # cisco_ios / cisco_ios_xe / aruba_os / huawei
    'host':        '192.168.1.1', # Switch IP-cím
    'username':    'admin',       # Felhasználónév
    'password':    'cisco',       # Jelszó
    'secret':      'enable',      # Enable jelszó (ha nincs, hagyd üresen: '')
    'port':        22,            # SSH port
    'timeout':     20,            # Kapcsolat timeout másodpercben
}

# ══════════════════════════════════════════════════
#  KONFIGURÁCIÓS PARANCSOK – IDE ÍRD A PARANCSOKAT
# ══════════════════════════════════════════════════

COMMANDS = [
    'hostname SW-CORE-01',
    'vlan 10',
    ' name MGMT',
    'vlan 20',
    ' name DATA',
    'interface GigabitEthernet0/1',
    ' description Uplink',
    ' switchport mode trunk',
    ' no shutdown',
    'ip domain-name local.lan',
    'spanning-tree mode rapid-pvst',
]

# ══════════════════════════════════════════════════
#  FUTTATÁS – EZT NE MÓDOSÍTSD
# ══════════════════════════════════════════════════

def run():
    log = []

    try:
        log.append(f"[INFO] Csatlakozás: {DEVICE['host']}:{DEVICE['port']} ...")

        conn = ConnectHandler(**DEVICE)

        if DEVICE.get('secret'):
            conn.enable()
            log.append("[INFO] Enable módba léptünk.")

        log.append(f"[INFO] Csatlakozva: {conn.find_prompt()}")
        log.append(f"[INFO] {len(COMMANDS)} parancs küldése...")

        output = conn.send_config_set(COMMANDS)
        log.append("[OUTPUT]")
        log.extend(output.splitlines())

        save = conn.save_config()
        log.append("[INFO] Konfiguráció elmentve.")
        log.extend(save.splitlines())

        conn.disconnect()
        log.append("[SIKER] Kész! Kapcsolat bontva.")

        return {'success': True, 'output': '\n'.join(log)}

    except NetMikoAuthenticationException:
        log.append("[ERROR] Hitelesítési hiba – ellenőrizd a felhasználónevet/jelszót!")
        return {'success': False, 'output': '\n'.join(log)}

    except NetMikoTimeoutException:
        log.append("[ERROR] Időtúllépés – a switch nem érhető el. Ellenőrizd az IP-t és a kábelt!")
        return {'success': False, 'output': '\n'.join(log)}

    except Exception as e:
        log.append(f"[ERROR] {str(e)}")
        return {'success': False, 'output': '\n'.join(log)}


if __name__ == '__main__':
    # Parancssorból is futtatható: python config_script.py
    result = run()
    print(result['output'])
