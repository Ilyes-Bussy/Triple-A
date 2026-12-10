import psutil
import platform

#CPU
 
# Utilisation du CPU
cpu_usage = psutil.cpu_percent(interval=1)
print(f"Utilisation du CPU: {cpu_usage}%")

# Nombre de coeur du CPU
cpu_core = psutil.cpu_count(logical=False)
print(f"Nombre de coeur du CPU : {cpu_core}")

# Fréquence CPU
cpu_frequence = psutil.cpu_freq()
print(f"Fréquence du CPU : {cpu_frequence.current:.0f} MHz (max {cpu_frequence.max:.0f} MHz")




#RAM

def human(n):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if n < 1024:
            return f'{n:.1f} {unit}'
        n /= 1024
    return f'{n:.1f} PiB'


# Total GB RAM
memory = psutil.virtual_memory()
print(f"Nombre total de GB de RAM : {human(memory.total)}")

# Utilisation RAM en GB
print(f"GB de RAM utilisée: {human(memory.used)}")

# Utilisation RAM en %
print(f"Pourcentage de RAM utilisée : {memory.percent}%")




# Info systeme

# Nom pc
info = psutil.Process ()
print(info.username())

#OS
print(f"Votre distribution est : {platform.freedesktop_os_release()["NAME"]}")
print(f"Vous êtes sur la version : {platform.freedesktop_os_release()["VERSION"]}")



# Demarrage 
import time
from datetime import datetime

boot = psutil.boot_time()
print('Demarrage :', datetime.fromtimestamp(boot).isoformat(' ', 'seconds'))

# Uptime
uptime = int(time.time() - boot)
hours, rest = divmod(uptime, 3600)
print(f'uptime: {hours} h {rest // 60} min')

# Nombre utilisateur
print('users logged in:', len(psutil.users()))

# IP
ip = psutil.net_if_addrs()
print(f"Votre adresse ip : {ip["wlp2s0"][0].address}")




# Info sur le processus 
p = psutil.Process()


for p in psutil.process_iter(["name", "cpu_percent", "memory_percent"]):
    print(p.info)















