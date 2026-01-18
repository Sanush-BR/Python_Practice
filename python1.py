import os
import platform
import psutil
import getpass

# print("OS:", platform.system())
# print("OS Version:",platform.version())
# print("Release:", platform.release())
# print("Architecture:", platform.machine())
# print("Processor:", platform.processor())
# print("Hostname:", platform.node())
# print("Python Version:", platform.python_version())
# print("CPU Cores:", os.cpu_count())

# print(os.getcwd())

# try:
#     os.mkdir("logs")
# except FileExistsError:
#     print("Directory exists")

# os.rmdir("logs")

# print(platform.system())

# if platform.system() == "Windows":
#     os.system("wmic logicaldisk get size,freespace,caption")
# elif platform.system() == "Linux":
#     os.system("df -kh")


# print(os.cpu_count())

# print("Hostname:", platform.node())


# print("\n===== CPU INFO =====")
# print("Physical cores:", psutil.cpu_count(logical=False))
# print("Total cores:", psutil.cpu_count(logical=True))
# print("CPU Usage:", psutil.cpu_percent(interval=1), "%")

# using os module to list the files and folder present in D:\Ferti_Recom

# print(os.environ)

# print(os.getenv("NAME1"))

# os.putenv("DEBUG","true")

# print("******************************")

# print(os.listdir("D:\Ferti_Recom"))

# print(os.getcwd())

# logged_user = os.getenv("USER")
# print("Logged user:",logged_user)

# username = getpass.getuser()
# print("Logged-in user:", username)

# os.chdir("C:")
# print(os.listdir("."))


# user = getpass.getuser()
# path = os.getcwd()
# ncpu = os.cpu_count()
# os_name = os.name


# with open('system_info.txt','w') as f:
#     f.write(f"User: {user}\n")
#     f.write(f"Path: {path}\n")
#     f.write(f"CPU: {ncpu}\n")
#     f.write(f"OS: {os_name}")

# print("System info exported to system_info.txt")

# with open('system_info.txt') as f:
#     print(f.read())


# try:
#     os.remove("system_info.txt")
# except FileNotFoundError:
#     print('File doesn\'t exists')

mem_stat = psutil.virtual_memory()
print(f"{mem_stat.percent}%")