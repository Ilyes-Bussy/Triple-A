import psutil, os , platform, time

#CPU
 
# Utilisation du CPU
cpu_usage = psutil.cpu_percent(interval=1)
print(f"Utilisation du CPU: {cpu_usage}%")

# Nombre de coeur du CPU
cpu_core = psutil.cpu_count(logical=False)
print(f"Nombre de coeur du CPU : {cpu_core}")

# Fréquence CPU
cpu_frequence = psutil.cpu_freq()
print(f"Fréquence du CPU : {cpu_frequence.current:.0f} MHz max {cpu_frequence.max:.0f} MHz")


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
info = platform.node()
print(f"Nom de la machine : {info}")

#OS
print(f"Votre distribution est : {platform.freedesktop_os_release()['NAME']}")
print(f"Vous êtes sur la version : {platform.freedesktop_os_release()['VERSION']}")

# Demarrage 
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
print(f"Votre adresse ip : {ip['ens33'][0].address}")


# Info sur le processus 
for p in psutil.process_iter(["cpu_percent"]): pass   
time.sleep(1)

procs = [p.info for p in psutil.process_iter(["name", "cpu_percent", "memory_percent"])]

print(f"{'NOM':<30} {'CPU %':>6} {'RAM %':>6}")
for p in procs:
    print(f"{p['name']:<30} {p['cpu_percent']:>6} {p['memory_percent'] or 0:>6.2f}")

print("\nTop 3 (CPU + RAM) :")
top3 = sorted(procs, key=lambda p: (p["cpu_percent"] or 0) + (p["memory_percent"] or 0), reverse=True)[:3]
for p in top3:
    print(f"{p['name']:<30} {p['cpu_percent']:>6} {p['memory_percent'] or 0:>6.2f}")


# Analyse fichier 

dossier = "/home/ilyes/Documents"

# Compteurs pour chaque extension
compteurs = {".txt": 0, ".py": 0, ".pdf": 0, ".jpg": 0}

# On parcourt le dossier et tous ses sous-dossiers
for chemin, sous_dossiers, fichiers in os.walk(dossier):
    for fichier in fichiers:
        extension = os.path.splitext(fichier)[1].lower()
        if extension in compteurs:
            compteurs[extension] += 1

# Total des 4 extensions
total = sum(compteurs.values())

# Affichage
print(f"Analyse du dossier : {dossier}")
for extension, nombre in compteurs.items():
    if total > 0:
        pourcentage = nombre / total * 100
    else:
        pourcentage = 0
    print(f"{extension} : {nombre} fichier(s) ({pourcentage:.1f} %)")

print(f"Total : {total} fichier(s)")


# --- Ajout minimal pour le site HTML ---
with open("template.html", "r", encoding="utf-8") as f:
    html = f.read()

top3_html = "".join(
    f"<li>{p['name']} — CPU: {p['cpu_percent']}% | RAM: {p['memory_percent'] or 0:.2f}%</li>"
    for p in top3
)

fichiers_html = "".join(
    f"<li>{ext} : {nb} fichier(s) ({(nb / total * 100) if total > 0 else 0:.1f} %)</li>"
    for ext, nb in compteurs.items()
)

html = html.replace("{{CPU_USAGE}}", f"{cpu_usage}%")
html = html.replace("{{CPU_CORE}}", str(cpu_core))
html = html.replace("{{CPU_FREQ}}", f"{cpu_frequence.current:.0f} MHz / max {cpu_frequence.max:.0f} MHz")
html = html.replace("{{RAM_TOTAL}}", human(memory.total))
html = html.replace("{{RAM_USED}}", human(memory.used))
html = html.replace("{{RAM_PERCENT}}", f"{memory.percent}%")
html = html.replace("{{NOM_PC}}", info)
html = html.replace("{{OS_NAME}}", platform.freedesktop_os_release()['NAME'])
html = html.replace("{{OS_VERSION}}", platform.freedesktop_os_release()['VERSION'])
html = html.replace("{{BOOT}}", datetime.fromtimestamp(boot).isoformat(' ', 'seconds'))
html = html.replace("{{UPTIME}}", f"{hours} h {rest // 60} min")
html = html.replace("{{USERS}}", str(len(psutil.users())))
html = html.replace("{{IP}}", ip['ens33'][0].address)
html = html.replace("{{TOP3}}", top3_html)
html = html.replace("{{DOSSIER}}", dossier)
html = html.replace("{{FICHIERS}}", fichiers_html)
html = html.replace("{{TOTAL_FICHIERS}}", str(total))

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
