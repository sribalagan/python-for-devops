# pod = {"name": "payment-api", "status": "Running", "restarts": 4}

# pod["restarts"] += 1

# print(pod["name"])
# print(pod["restarts"])
# print(pod.get("node", "unknown"))

# print(pod.keys())
# print(pod.values())
# print(pod.items())

# deployment = {"name": "payment-api", "replicas": 2, "namespace": "prod"}

# print(deployment["name"])
# deployment["replicas"] += 2
# print(deployment["replicas"])
# deployment["image"] = "payment:v2"
# print(deployment.get("owner", "unknown"))

# statuses = ["Running", "Failed", "Running", "Pending", "Running", "Failed"]
# status_count = {}

# for status in statuses:
#     if status in status_count:
#         status_count[status] += 1
#     else:
#         status_count[status] = 1

# print(status_count)

# pod = {"name": "api-1", "status": "Running"}

# if pod.get("restarts", 0) > 3:
#     print("Too many restarts")
# else:
#     print("OK")

# error_ips = ["10.0.0.7", "10.0.0.9", "10.0.0.7", "10.0.0.5", "10.0.0.9"]

# unique_ips = set(error_ips)
# print(len(unique_ips))
# print(unique_ips)

# def check_disk(usage):
#     if usage > 80:
#         return "ALERT"
#     else:
#         return "OK"

# print(check_disk(91))
# print(check_disk(45))

# pods = [
#     {"name": "web-1", "status": "Running"},
#     {"name": "api-1", "status": "Failed"},
#     {"name": "db-1", "status": "Pending"},
# ]

# def get_unhealthy_pods(pod_list):
#     unhealthy = []
#     for pod in pod_list:
#         if pod["status"] != "Running":
#             unhealthy.append(pod["name"])
#     return unhealthy

# print(get_unhealthy_pods(pods))


# def count_pod_statuses(pod_list):
#     status_count = {}
#     for pod in pod_list:
#         status = pod["status"]
#         if status in status_count:
#             status_count[status] += 1
#         else:
#             status_count[status] = 1
#     return status_count

# print(count_pod_statuses(pods))

# servers = [
#     {"name": "web-1", "cpu": 92},
#     {"name": "web-2", "cpu": 40},
# ]

# for server in servers:
#     if server["cpu"] > 80:
#         print(server["name"])

# print("Checked " + str(len(servers)) + " servers")

# logs = [
#     "ERROR payment-api timeout",
#     "INFO auth-api started",
#     "ERROR cart-api crashed",
#     "WARNING auth-api slow",
#     "ERROR payment-api timeout",
# ]

# def count_errors(log_list):
#     error_count = {}
#     for log in log_list:
#         if log.startswith("ERROR"):
#             service = log.split()[1]
#             if service in error_count:
#                 error_count[service] += 1
#             else:
#                 error_count[service] = 1
#     return error_count

# print(count_errors(logs))




# servers = [
#     {"name": "web-1", "cpu": 91},
#     {"name": "web-2", "cpu": 45},
#     {"name": "db-1"},
#     {"name": "api-1", "cpu": 85},
# ]


# def get_busy_servers(server_list, limit=80):
#     busy = []
#     for server in server_list:
#         cpu_usage = server.get("cpu", 0)
#         if cpu_usage > limit:
#             busy.append(server["name"])
#     return sorted(busy)

# print(get_busy_servers(servers))




access_logs = [
    "10.0.0.5 GET /api/pay 500",
    "10.0.0.7 GET /api/auth 200",
    "10.0.0.5 POST /api/pay 503",
    "bad line",
    "10.0.0.9 GET /api/cart 404",
    "10.0.0.7 GET /api/pay 502",
]

def failing_ips(log_list):
    failed = set()
    for log in log_list:
        parts = log.split()
        if len(parts) == 4:
            ip = parts[0]
            status_code = parts[-1]
            if status_code.startswith("5"):
                failed.add(ip)
    return sorted(failed)

print(failing_ips(access_logs))