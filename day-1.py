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

pod_name = "payment-api"
restart_count = 4
print(f"Restart count is: {restart_count}")
memory_usage = 61.8
is_running = True
restart_count = restart_count + 1
is_running = False
last_error = "OOMKilled"

print(f"Pod name is: {pod_name}")
print(f"Restart count is: {restart_count}")
print(f"Memory usage is: {memory_usage}")
print(f"Is pod running? {is_running}")
print(f"Last error: {last_error}")