# Python Concurrency Lab AI
โดย นางสาวกรวรรณ ลีเลิศวงศ์สกุล เลขนักศึกษา : 6810110005

โปรเจกต์นี้เป็นการทดลองใช้
- Thread
- Asyncio
- Process Pool

เพื่อเรียนรู้การทำงานแบบทำงานพร้อมกัน (Concurrency)


# 1. Thread Example

ไฟล์ thread_example/download_simulation.py

แนวคิด
ใช้ Thread จำลองการ download ไฟล์ 2 ไฟล์พร้อมกัน
โดยปกติถ้าไม่ใช้ Thread โปรแกรมจะ download ทีละไฟล์ ทำให้ใช้เวลานาน
Thread ช่วยให้สามารถทำงานพร้อมกันได้

หลักการทำงาน
- ใช้ threading.Thread()
- สร้าง function download()
- ใช้ start() เพื่อเริ่ม Thread
- ใช้ join() เพื่อรอให้ Thread ทำงานเสร็จ

ผลลัพธ์ -> ไฟล์ทั้งสองจะ download พร้อมกัน ไม่ต้องรอทีละไฟล์

เหมาะกับงานที่ต้องรอ เช่น download, network, อ่านไฟล์


# 2. Asyncio Example

ไฟล์ asyncio_example/async_countdown.py

แนวคิด 
ใช้ asyncio สร้าง timer 2 ตัว
Asyncio ใช้ event loop แทน Thread

หลักการทำงาน
- ใช้ async def
- ใช้ await asyncio.sleep()
- ใช้ asyncio.run()

ผลลัพธ์ -> Timer จะนับพร้อมกัน

เหมาะกับงาน เช่น network, web server, API
(ใช้ memory น้อยกว่า thread)


# 3. Process Pool Example

ไฟล์ process_pool_example/calculate_square.py

แนวคิด 
ใช้ Process Pool คำนวณเลขหลายตัวพร้อมกัน
Process ใช้ CPU หลาย Core

หลักการทำงาน
- ใช้ ProcessPoolExecutor
- ใช้ executor.map()

ผลลัพธ์ -> คำนวณเร็วขึ้น

เหมาะกับงานคำนวณหนัก เช่น AI, image processing, math

