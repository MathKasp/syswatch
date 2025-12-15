import platform
import psutil
from datetime import datetime

def collecter_info_systeme():
    info_system = {}
    info_system['os'] = platform.system()
    info_system['version'] = platform.version()
    info_system['architecture'] = platform.architecture()
    info_system['hostname'] = platform.uname()
    # info_system['python'] = platform.python_version()
    return info_system

def collecter_cpu():
    info_cpu = {}
    info_cpu['coeurs_physiques'] = psutil.cpu_count()
    info_cpu['coeurs_logiques'] = psutil.cpu_count(logical=True)
    info_cpu['utilisation'] = psutil.cpu_percent(interval=1)
    return info_cpu

def collecter_memoire():
    info_memoire = {}
    memory = psutil.virtual_memory()
    gigaTotal = memory.total / (1024.0 ** 3)
    gigaDispo = memory.available / (1024.0 ** 3)
    usage = memory.percent
    info_memoire['total'] = gigaTotal
    info_memoire['disponible'] = gigaDispo
    info_memoire['pourcentage'] = usage
    return info_memoire

def collecter_disques():
    info_disque = {}
    bas = psutil.disk_usage('/')
    info_disque["/"] = bas.percent 
    try:         
        info_disque['home_usage_percent'] = psutil.disk_usage('D:').percent     
    except FileNotFoundError:         
        info_disque['home_usage_percent'] = None     
        return info_disque

def collecter_tout():
    dico_final = {}
    dico_final['Informations du Système : '] = collecter_info_systeme()
    dico_final['Informations CPU : '] = collecter_cpu()
    dico_final['Informations Mémoire : '] = collecter_memoire()
    dico_final['Informations Disque : '] = collecter_disques()
    dico_final['timestamp : '] = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
    return dico_final
