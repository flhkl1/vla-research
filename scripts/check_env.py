"""Print the facts HARDWARE.md needs. Run: python scripts/check_env.py"""

import importlib
import platform
import shutil
import subprocess
import sys


def version(name):
    try:
        module = importlib.import_module(name)
        return getattr(module, "__version__", "installed")
    except Exception as error:  # report, never crash
        return f"missing ({type(error).__name__})"


def sysctl(key):
    try:
        return subprocess.run(
            ["sysctl", "-n", key], capture_output=True, text=True, check=True
        ).stdout.strip()
    except Exception:
        return "unknown"


def main():
    print("machine:", platform.machine(), platform.platform())
    print("chip:", sysctl("machdep.cpu.brand_string"))
    mem = sysctl("hw.memsize")
    if mem.isdigit():
        print("memory_gb:", round(int(mem) / 2**30, 1))
    free = shutil.disk_usage(".").free / 2**30
    print("free_disk_gb:", round(free, 1))
    print("python:", sys.version.split()[0])
    for name in ["torch", "lerobot", "mujoco", "stable_baselines3", "sklearn"]:
        print(f"{name}:", version(name))
    try:
        import torch

        print("mps_available:", torch.backends.mps.is_available())
        print("cuda_available:", torch.cuda.is_available())
    except Exception:
        pass


if __name__ == "__main__":
    main()
