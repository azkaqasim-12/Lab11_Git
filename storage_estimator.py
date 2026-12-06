
# CS-117 Lab 10 - Digital File Storage & Transfer Estimator

# Algorithm:
# START
# INPUT student_name, file_count, average_size_mb, upload_speed_mbps
# COMPUTE total_mb = file_count * average_size_mb
# COMPUTE total_gb = total_mb / 1024
# COMPUTE total_megabits = total_mb * 8
# COMPUTE transfer_seconds = total_megabits / upload_speed_mbps
# COMPUTE transfer_minutes = transfer_seconds / 60
# OUTPUT all results
# END

# Note: The transfer time is an ideal estimate. It ignores real-world
# overhead, network congestion, and server limits.

# --- Input ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# --- Processing ---
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# --- Output ---
print("Student:", student_name)
print(f"Total storage (MB): {total_mb:.2f}")
print(f"Approx. total storage (GB): {total_gb:.2f}")
print(f"Average file size (GB): {average_size_mb / 1024:.2f}")
print(f"Ideal transfer time (seconds): {transfer_seconds:.2f}")
print(f"Ideal transfer time (minutes): {transfer_minutes:.2f}")