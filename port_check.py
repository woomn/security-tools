"""
port_check.py - Check whether a single TCP port is open or closed.
port_check.py - เช็กว่า TCP port เดียวเปิดหรือปิด

Only scan your own machines or labs you are allowed to test.
ใช้กับเครื่องของตัวเองหรือ lab ที่ได้รับอนุญาตเท่านั้น
"""

import socket
import sys
# TODO 1: รับ IP และ port จากผู้ใช้ (input() หรือ sys.argv)
ip = input("Target IP: ")
try:
    port = int(input("Port: "))
except ValueError:
    print("Port must be a number")
    sys.exit(1)

if port < 1 or port > 65535:
    print("Port must be between 1 and 65535")
    sys.exit(1)

# TODO 2: สร้าง socket แบบ TCP (AF_INET, SOCK_STREAM)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# TODO 3: settimeout(1) กันไม่ให้ค้าง
s.settimeout(1)

# TODO 4: connect_ex((ip, port)) -> 0 = open, ค่าอื่น = closed
result = s.connect_ex((ip, port))
if result == 0:
    print(f"Port {port} is OPEN")
else:
    print(f"Port {port} is CLOSED")

# TODO 5: close() socket
s.close()
# BONUS: try/except รับกรณีพิมพ์ port ไม่ใช่ตัวเลข หรือ IP ผิด
