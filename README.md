# Smart Grade API Project 🎓

โปรเจกต์ส่งงานรายวิชา Object-Oriented Programming (OOP) ระบบคำนวณเกรดอัตโนมัติ พัฒนาด้วย FastAPI

## 👥 ข้อมูลสมาชิก
- **ชื่อทีม:** สมาร์ทเกรด
- **สมาชิกในกลุ่ม:**
  1.นางสาวธวัลรัตน์ โชติบุญ รหัสนักศึกษา 68114540272

---

## 🛠 วิธีติดตั้งและใช้งาน (Installation)

1. เตรียม Environment
สร้างพื้นที่จำลองสำหรับติดตั้ง Library:

# สำหรับ Mac/Linux (ถ้าไม่ได้ให้ลองใช้ python3)
```bash
python3 -m venv .venv
```

# สำหรับ Windows
```bash
python -m venv .venv
```
2. เปิดใช้งาน Environment (สำคัญ)
- **Mac/Linux:** `source .venv/bin/activate`
- **Windows:** `.venv\Scripts\activate`

3. ติดตั้ง Library

```Bash
pip install -r requirements.txt
```

4. วิธีรันโปรแกรม
พิมพ์คำสั่งนี้ใน Terminal เพื่อเริ่มรัน API:

```bash
uvicorn main:app --reload
```
ถ้าขึ้นว่า Application startup complete. แสดงว่าระบบพร้อมใช้งานแล้ว


🚀 วิธีการทดสอบระบบ (How to Test)
ทดสอบการคำนวณเกรดได้ง่ายๆ ผ่านหน้า Swagger UI:

1.เปิด Browser ไปที่ลิงก์: http://127.0.0.1:8000/docs

2.หาแถบสีเขียว POST /calculate-grade แล้วคลิกเปิดออกมา

3.กดปุ่ม Try it out ทางมุมขวาบน

4.ในช่อง Request Body ให้กรอกข้อมูลคะแนนที่ต้องการทดสอบ

5.กดปุ่ม Execute สีน้ำเงิน เพื่อดูผลลัพธ์การคำนวณเกรด