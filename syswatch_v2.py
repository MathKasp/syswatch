import collector

#region Version sans l'affichage
# def systemInfo(): # 2
#     return platform.system(), platform.version(), platform.architecture(), platform.uname(), platform.python_version()

# def cpuInfo(): # 3
#     return psutil.cpu_count(), psutil.cpu_count(logical=True), psutil.cpu_percent()

# def memory(): # 4
#     memory = psutil.virtual_memory()
#     gigaTotal = memory.total / (1024.0 ** 3)
#     gigaDispo = memory.available / (1024.0 ** 3)
#     usage = memory.percent
#     return gigaTotal, gigaDispo, usage

# def disque():
#     bas = psutil.disk_usage('/')
#     return bas.percent
#endregion


def afficher_system(): # 2
    info_system = collector.collecter_info_systeme()
    print ('=== Système ===')
    for id, valeur in info_system.items():
        print(f"{id} : {valeur}")
    print('___')
    return

def afficher_cpu(): # 3
    info_cpu = collector.collecter_cpu()
    print ('=== CPU ===')
    for id, valeur in info_cpu.items():
        print(f"{id} : {valeur}")
    print('___')
    return

def afficher_mémoire(): # 4
    info_mem = collector.collecter_memoire()
    print ('=== Mémoire ===')
    for id, valeur in info_mem.items():
        print(f"{id} : {valeur}")
    print('___')
    return

def afficher_disque():
    info_disq = collector.collecter_disques()
    print ('=== Disque ===')
    for id, valeur in info_disq.items():
        print(f"{id} : {valeur}")
    print('___')
    return

def octets_vers_go(octets):
    go = octets / (1024.0 ** 3)
    return str(go) + ' GB'

def afficher_tout():
    afficher_system(), afficher_cpu(), afficher_mémoire(), afficher_disque()

if __name__ == "__main__":
    print ('=== Syswatch v1.0 ===')
    afficher_tout()