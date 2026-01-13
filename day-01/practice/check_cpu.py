import psutil

def get_cpu_details():
    user_cpu_threshold = int(input("Enter CPU threshold:"))

    sys_cpu_threshold = psutil.cpu_percent(interval=1)

    if sys_cpu_threshold > user_cpu_threshold:
        print("CPU alert mail sent...")
        print(sys_cpu_threshold)


get_cpu_details()