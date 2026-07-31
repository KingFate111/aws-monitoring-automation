import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

print("========== SERVER HEALTH ==========")
print("Time :", datetime.now())
print("CPU :", cpu,"%")
print("RAM :", memory,"%")
print("Disk :", disk,"%")

if cpu > 80:
    print("⚠ High CPU Usage")

if memory > 80:
    print("⚠ High Memory Usage")

if disk > 80:
    print("⚠ Disk Almost Full")
