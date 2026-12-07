import subprocess
import sys

# Run the compiled C executable with line buffering forced via stdbuf
process = subprocess.Popen(
    ["stdbuf", "-oL", "./sen5x_i2c_example_usage"], 
    stdout=subprocess.PIPE, 
    stderr=subprocess.STDOUT, 
    universal_newlines=True,
    cwd="/home/listic/Work/Violentometer/raspberry-pi-i2c-sen5x"
)

for line in process.stdout:
    # Print or process lines containing environmental values
    if any(keyword in line for keyword in ["Ambient", "Mass concentration", "Voc", "Nox"]):
        print(line.strip())
