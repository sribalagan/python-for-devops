#server_name = "web_01"
#print(f"Server name is: {server_name}")

#pod_count = 3
#new_pods = "2"

#print(pod_count)
##print(pod_count + int(new_pods))
##print(new_pods + new_pods)

#cpu_usage = 72.5
#is_healthy = True
#last_error = None
#replicas = "3"

#print(type(cpu_usage))
#print(type(is_healthy))
#print(type(last_error))
#print(type(replicas))

# pod_name = "payment-api"
# restart_count = 4
# print(f"Restart count is: {restart_count}")
# memory_usage = 61.8
# is_running = True
# restart_count = restart_count + 1
# is_running = False
# last_error = "OOMKilled"

# print(f"Pod name is: {pod_name}")
# print(f"Restart count is: {restart_count}")
# print(f"Memory usage is: {memory_usage}")
# print(f"Is pod running? {is_running}")
# print(f"Last error: {last_error}")

# raw_name = "   Payment-API-7f9c   "
# is_payment  = raw_name.strip().lower().startswith("payment")
# pod_id = raw_name.strip().split("-")[-1]

# print(raw_name.strip().lower())
# print(is_payment)
# print(pod_id)


# log_line = "2026-12-27 ERROR 10.0.0.5 GET /api/pay 500"
# line_parts = log_line.split(" ")
# status_code = int(line_parts[-1])
# is_error = line_parts[-1] == "500"
# level = line_parts[1]
# ip_address = line_parts[2]

# print(f"Level: {level}")
# print(f"IP Address: {ip_address}")
# print(f"Status: {status_code}")
# print(f"Is error: {is_error}")

# image = "myregistry.azurecr.io/payment-api:v2.4"

# tag   = image.split(":")[1]
# value = tag == "v2.4"

# print(f"Tag: {tag}")
# print(value)

# pod_statuses = ["Running", "Failed", "Pending", "Failed", "Running"]
# problem_count = 0
# for status in pod_statuses:
#     if status == "Running":
#         continue
#     problem_count += 1
# print(f"Total failed pods: {problem_count}")


# server_cpus = [45, 92, 67, 88, 30,99]
# critical_servers = 0
# for cpu in server_cpus:
#     if cpu > 80:
#         critical_servers += 1
# print(f"Number of critical servers: {critical_servers}")