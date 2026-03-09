# HardwareScope_Multibase

A minimalist cross-platform hardware scanner written in Python.  
Supports **Windows, macOS, and Linux**, displaying CPU, GPU, RAM, Storage, Monitors, and basic device information.

---

## Features

- **CPU:** Physical & logical cores, frequency, usage
- **GPU:** 
  - Windows: WMI module optional (`wmi`)  
  - macOS: `system_profiler SPDisplaysDataType`  
  - Linux: `lspci`
- **RAM:** Total, used, free, percentage
- **Storage:** Mounted partitions/drives with usage
- **Monitors:** Resolution and monitor name (requires `screeninfo` on Windows)
- **Device Tree:** Windows only

---

## Installation & Dependencies

Install required Python packages:

```bash
pip install psutil screeninfo wmi
