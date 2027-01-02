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


# pod_name = "web-7f9c"

# print(pod_name[0])
# print(pod_name[0:3])
# print(pod_name.split("-")[1])
# print(pod_name.upper())
# print(pod_name)


# pod_status = "Running"

# if pod_status == "Running":
#     print("Pod is healthy")
# elif pod_status == "Pending":
#     print("Pod is waiting")
# else:
#     print("check the pod")


# pods = ["Running", "Failed", "Running", "Pending"]
# problem_count = 0

# for number, status in enumerate(pods, start=1):
#     if status == "Running":
#         continue
#     problem_count += 1
#     print(f"Pod {number}: {status}")

# print(f"Problem pods: {problem_count}")



# queue = ["auth-api", "payment-api", "search-api"]
# queue.remove("search-api")
# queue.sort()
# print(queue)
# print(f"Total: {len(queue)}")


# pods = ["web-1", "api-1", "db-1"]
# statuses = ["Failed", "Running", "Failed"]
# failed_pods = []

# for pod, status in zip(pods, statuses):
#     if status == "Failed":
#         failed_pods.append(pod)

# print(f"Failed pods: {failed_pods}")


pods = ["web-1", "api-1", "web-2", "db-1"]

web_pods = [pod for pod in pods if pod.startswith("web")]
print(f"Web pods: {web_pods}")