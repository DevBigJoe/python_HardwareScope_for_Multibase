import os
import platform
import psutil
import subprocess


# CPU Information
def get_cpu_info():
    """Print CPU details: physical/logical cores, max frequency, usage."""
    print("=== CPU ===")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Logical cores: {psutil.cpu_count(logical=True)}")
    try:
        freq = psutil.cpu_freq()
        if freq:
            print(f"Max Frequency: {freq.max:.2f} MHz")
    except:
        print("Could not fetch CPU frequency.")
    print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")
    print()


# RAM Information
def get_ram_info():
    """Print RAM usage statistics."""
    print("=== RAM ===")
    mem = psutil.virtual_memory()
    total_gb = mem.total / (1024**3)
    used_gb = mem.used / (1024**3)
    free_gb = mem.available / (1024**3)
    print(f"Total: {total_gb:.2f} GB")
    print(f"Used: {used_gb:.2f} GB")
    print(f"Free: {free_gb:.2f} GB")
    print(f"RAM Usage: {mem.percent}%")
    print()


# Storage Information
def get_storage_info():
    """Print storage usage for all mounted drives."""
    print("=== Storage ===")
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
            total = usage.total / (1024**3)
            used = usage.used / (1024**3)
            free = usage.free / (1024**3)
            print(f"{part.device} ({part.mountpoint}) - Total: {total:.2f} GB, Used: {used:.2f} GB, Free: {free:.2f} GB")
        except PermissionError:
            continue
    print()


# GPU Information (basic)
def get_gpu_info():
    """Print basic GPU information based on OS."""
    print("=== GPU ===")
    system = platform.system()
    if system == "Windows":
        # WMI module optional; fallback message if not installed
        try:
            import wmi
            c = wmi.WMI()
            for gpu in c.Win32_VideoController():
                vram_gb = int(gpu.AdapterRAM or 0) / (1024**3)
                print(f"{gpu.Name} - {vram_gb:.2f} GB VRAM - Driver: {gpu.DriverVersion}")
        except ImportError:
            print("Install 'wmi' module for GPU info on Windows: pip install wmi")
        except:
            print("Could not fetch GPU info on Windows.")
    elif system == "Darwin":  # macOS
        try:
            output = subprocess.check_output(["system_profiler", "SPDisplaysDataType"], text=True)
            for line in output.splitlines():
                if "Chipset Model" in line or "VRAM" in line:
                    print(line.strip())
        except:
            print("Could not fetch GPU info on macOS.")
    else:  # Linux
        try:
            output = subprocess.check_output(["lspci"], text=True)
            for line in output.splitlines():
                if "VGA compatible controller" in line or "3D controller" in line:
                    print(line.strip())
        except:
            print("Could not fetch GPU info on Linux.")
    print()


# Monitor Information (basic)
def get_monitor_info():
    """Print basic monitor information."""
    print("=== Monitors ===")
    system = platform.system()
    if system == "Windows":
        try:
            import screeninfo
            for m in screeninfo.get_monitors():
                print(f"{m.name} - {m.width}x{m.height}")
        except ImportError:
            print("Install 'screeninfo' module for monitor info: pip install screeninfo")
        except:
            print("Could not fetch monitor info on Windows.")
    elif system == "Darwin":  # macOS
        try:
            output = subprocess.check_output(["system_profiler", "SPDisplaysDataType"], text=True)
            for line in output.splitlines():
                if "Resolution" in line:
                    print(line.strip())
        except:
            print("Could not fetch monitor info on macOS.")
    else:  # Linux
        try:
            output = subprocess.check_output(["xrandr","--query"], text=True)
            for line in output.splitlines():
                if " connected " in line:
                    parts = line.split()
                    name = parts[0]
                    res = [p for p in parts if "+" in p and "x" in p]
                    res_str = res[0] if res else "Unknown"
                    print(f"{name} - {res_str}")
        except:
            print("Could not fetch monitor info on Linux.")
    print()


# Device Tree (Windows only)
def get_device_tree():
    """Print basic device tree (Windows only)."""
    print("=== Devices ===")
    system = platform.system()
    if system == "Windows":
        try:
            output = subprocess.check_output(
                ["powershell", "Get-PnpDevice | Select FriendlyName,Class,Status | Format-Table -AutoSize"],
                text=True
            )
            print(output)
        except:
            print("Could not fetch device tree on Windows.")
    else:
        print("Device tree not implemented for this platform.")
    print()


# Full Scan
def full_scan():
    """Perform full hardware scan and print all info."""
    get_cpu_info()
    get_gpu_info()
    get_ram_info()
    get_storage_info()
    get_monitor_info()
    get_device_tree()


# Main
if __name__ == "__main__":
    full_scan()