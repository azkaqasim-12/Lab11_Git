# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
#
# Algorithm:
#   START
#   INPUT student_name, file_count, average_size_mb, upload_speed_mbps
#   COMPUTE total_mb          = file_count * average_size_mb
#   COMPUTE total_gb          = total_mb / 1024
#   COMPUTE total_megabits    = total_mb * 8
#   COMPUTE transfer_seconds  = total_megabits / upload_speed_mbps
#   COMPUTE transfer_minutes  = transfer_seconds / 60
#   OUTPUT all results
#   END
#
# Note: the transfer time is an ideal estimate. It ignores real-world
# overhead, network congestion, and server limits.

# --- Input (input() always returns text, so numbers must be converted) ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))              # whole number
average_size_mb = float(input("Enter average file size in MB: "))   # decimal
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))    # decimal

# --- Processing ---
total_mb = file_count * average_size_mb              # total storage in megabytes
total_gb = total_mb / 1024                           # 1 GB = 1024 MB
total_megabits = total_mb * 8                        # 1 byte = 8 bits, so MB -> Mb
transfer_seconds = total_megabits / upload_speed_mbps  # time = data / speed
transfer_minutes = transfer_seconds / 60

# --- Output ---
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
