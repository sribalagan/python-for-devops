# cpu_usage = "80"
# cpu_limit = 90

# print(type(cpu_usage))
# print(type(cpu_limit))
# print(f"CPU: {cpu_usage}%")
# print("CPU: {cpu_usage}%")

# deployment_name = input("Enter deployment name: ")
# namespace = input("Enter namespace: ")
# result = f"Deploying {deployment_name} to {namespace}"
# print(result)

# print(type(result))

server_name = input("Enter server name: ")
cpu_usage = float(input("Enter CPU usage: "))
disk_usage = float(input("Enter disk usage: "))
print(f"---Report for {server_name}---")
print(f"CPU usage: {cpu_usage}%")
print(f"Disk usage: {disk_usage}%")
print(type(cpu_usage))