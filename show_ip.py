import socket
import tkinter as tk


def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
    except Exception:
        ip = "无法获取IP"
    return ip


root = tk.Tk()
root.title("IP地址")
root.attributes("-fullscreen", True)
root.configure(bg="black")
root.bind("<Escape>", lambda e: root.destroy())

ip = get_ip()
hostname = socket.gethostname()

tk.Label(root, text=ip, font=("Arial", 160, "bold"), fg="#00FF00", bg="black").pack(expand=True)
tk.Label(root, text=f"主机名: {hostname}", font=("Arial", 40), fg="gray", bg="black").pack(pady=(0, 20))
tk.Label(root, text="按 ESC 退出", font=("Arial", 20), fg="gray", bg="black").pack(pady=(0, 40))

root.mainloop()
