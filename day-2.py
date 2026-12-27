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

# server_name = input("Enter server name: ")
# cpu_usage = float(input("Enter CPU usage: "))
# disk_usage = float(input("Enter disk usage: "))
# print(f"---Report for {server_name}---")
# print(f"CPU usage: {cpu_usage}%")
# print(f"Disk usage: {disk_usage}%")
# print(type(cpu_usage))

# pods = 17
# per_node = 5

# print(pods // per_node)
# print(pods % per_node)
# print(pods / per_node > 3 and pods % per_node == 0)

# total_memory = int(input("Enter total memory: "))
# used_memory = int(input("Enter used memory: "))
# free_memory = total_memory - used_memory
# used_percentage = (used_memory % total_memory)
# needs_alert = used_percentage > 80  
# print(f"Free memory: {free_memory}MB")
# print(f"Used percentage: {used_percentage:.2f}%")
# print(f"Needs alert? {needs_alert}")


pod_name = "web-7f9c"

print(pod_name[0])
print(pod_name[0:3])
print(pod_name.split("-")[1])
print(pod_name.upper())
print(pod_name)