# security-tools

Small Python security tools I write while learning cybersecurity.
เครื่องมือ Python ด้าน security ที่เขียนเองระหว่างเรียน Cyber Security

| Tool | What it does / ทำอะไร |
|------|--------------|
| `port_check.py` | Checks whether a single TCP port is open or closed / เช็กว่า TCP port เดียวเปิดหรือปิด |

> Use these tools only on systems you own or are allowed to test.
> ใช้กับเครื่องของตัวเองหรือระบบที่ได้รับอนุญาตให้ทดสอบเท่านั้น

## port_check.py

### How it works / ทำงานยังไง

1. The script asks for a target IP and a port number.
   ถาม IP เป้าหมายและหมายเลข port
2. It checks the input. The port must be a number from 1 to 65535.
   เช็กค่าที่พิมพ์ port ต้องเป็นตัวเลข 1–65535
3. It creates a TCP socket and tries to connect to that IP and port.
   สร้าง socket แบบ TCP แล้วลองเชื่อมต่อไปที่ IP และ port นั้น
4. If the connection works, the port is **open**. If not, the port is **closed**.
   ถ้าเชื่อมต่อได้ แปลว่า port **เปิด** ถ้าไม่ได้ แปลว่า port **ปิด**
5. It waits only 1 second (timeout), so it does not hang.
   รอแค่ 1 วินาที (timeout) โปรแกรมจะได้ไม่ค้าง

### Usage / วิธีใช้

```bash
python3 port_check.py
```

Example output / ตัวอย่างผลลัพธ์:

```text
Target IP: 127.0.0.1
Port: 8000
Port 8000 is OPEN
```

```text
Target IP: 127.0.0.1
Port: 8001
Port 8001 is CLOSED
```

```text
Target IP: 127.0.0.1
Port: acv
Port must be a number
```

```text
Target IP: 127.0.0.1
Port: 99999
Port must be between 1 and 65535
```

### How I tested it / ทดสอบยังไง

I started a small web server on my own Mac to open port 8000.
เปิด web server เล็กๆ บน Mac ของตัวเองเพื่อให้ port 8000 เปิดอยู่

```bash
python3 -m http.server 8000
```

Then I tested these cases. / จากนั้นทดสอบเคสเหล่านี้

| Input | Expected result / ผลที่ควรได้ |
|-------|-----------------|
| `8000` | OPEN — the web server is listening / มี web server รอฟังอยู่ |
| `8001` | CLOSED — nothing is listening / ไม่มีโปรแกรมรอฟัง |
| `acv` | "Port must be a number" / ไม่ใช่ตัวเลข |
| `99999` | "Port must be between 1 and 65535" / เกินช่วงของ port |

### What I learned / สิ่งที่ได้เรียนรู้

- **Read the last line of the error first.** I typed `SOC_STREAM` instead of `SOCK_STREAM`. Python showed `AttributeError` and even said "Did you mean: 'SOCK_STREAM'?"
  **อ่านบรรทัดสุดท้ายของ error ก่อน** พิมพ์ `SOC_STREAM` แทน `SOCK_STREAM` Python ขึ้น `AttributeError` และใบ้ให้ด้วยว่า "Did you mean: 'SOCK_STREAM'?"
- **`input()` always gives a string.** I got `TypeError` because the port was text, not a number. I fixed it with `int(input(...))`.
  **`input()` ได้ค่าเป็นข้อความเสมอ** เจอ `TypeError` เพราะ port เป็นข้อความ ไม่ใช่ตัวเลข แก้ด้วย `int(input(...))`
- **Handle bad input.** If the user types letters, `int()` raises `ValueError`. I used `try/except` to show a clear message instead of crashing.
  **ดักค่าที่พิมพ์ผิด** ถ้าพิมพ์ตัวอักษร `int()` จะเกิด `ValueError` ใช้ `try/except` แสดงข้อความเตือนแทนการพัง
- **Indentation matters in Python.** My port range check did not work because I put the `if` inside the `except` block. Moving it out fixed the problem.
  **การเยื้องสำคัญใน Python** ตอนแรกเช็กช่วง port ไม่ทำงาน เพราะวาง `if` ไว้ในบล็อก `except` ย้ายออกมาแล้วใช้ได้
- **An open port means a program is listening on it.** Port 8000 was open only because the web server was running.
  **port ที่เปิดอยู่แปลว่ามีโปรแกรมรอฟังอยู่** port 8000 เปิดเพราะมี web server รันอยู่เท่านั้น
