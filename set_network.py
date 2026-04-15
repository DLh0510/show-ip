import subprocess
import sys
import ctypes
import tkinter as tk
from tkinter import messagebox


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False


def run_as_admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()


def get_adapter_name():
    r = subprocess.run(
        ["powershell", "-Command",
         "(Get-NetAdapter | Where-Object {$_.Status -eq 'Up' -and $_.InterfaceDescription -notlike '*Virtual*'} | Select-Object -First 1).Name"],
        capture_output=True, text=True
    )
    return r.stdout.strip() or "以太网"


def apply_ip():
    x = entry.get().strip()
    if not x.isdigit() or not (1 <= int(x) <= 254):
        messagebox.showerror("错误", "请输入 1-254 之间的数字")
        return

    ip = f"172.16.28.{x}"
    adapter = get_adapter_name()
    cmds = [
        f'netsh interface ip set address name="{adapter}" static {ip} 255.255.255.0 172.16.28.254',
        f'netsh interface ip set dns name="{adapter}" static 222.85.85.85 primary',
        f'netsh interface ip add dns name="{adapter}" 114.114.114.114 index=2',
    ]
    try:
        for cmd in cmds:
            subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        messagebox.showinfo("成功", f"IP已设置为 {ip}")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("失败", f"设置失败:\n{e.stderr}")


if not is_admin():
    run_as_admin()

root = tk.Tk()
root.title("网络设置工具")
root.geometry("400x220")
root.resizable(False, False)

tk.Label(root, text="网络设置工具", font=("Arial", 16, "bold")).pack(pady=(15, 5))
tk.Label(root, text="IP: 172.16.28.x  掩码: 255.255.255.0", font=("Arial", 10)).pack()
tk.Label(root, text="网关: 172.16.28.254  DNS: 222.85.85.85 / 114.114.114.114", font=("Arial", 10)).pack()

frame = tk.Frame(root)
frame.pack(pady=15)
tk.Label(frame, text="172.16.28.", font=("Arial", 14)).pack(side=tk.LEFT)
entry = tk.Entry(frame, width=5, font=("Arial", 14), justify="center")
entry.pack(side=tk.LEFT)
entry.focus()

tk.Button(root, text="应用设置", font=("Arial", 12), command=apply_ip, width=15).pack(pady=10)
root.bind("<Return>", lambda e: apply_ip())
root.mainloop()
