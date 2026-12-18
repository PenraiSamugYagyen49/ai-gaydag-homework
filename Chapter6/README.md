# Chapter 6: <GAYDAG>

## ชื่อ-นามสกุล และรหัสนักศึกษา
<ศุภกฤต แพทย์ศาสตร์> (<6814951034>)

## โมเดล AI ที่ใช้
<NitharsanY2023/waste-classification> — <(https://huggingface.co/NitharsanY2023/waste-classification)>

## รายละเอียดการทำงานของแอปพลิเคชัน
<เป็นโมเดลจำแนกภาพ (Vision Transformer) ที่รับรูปขยะแล้วบอกว่าเป็นประเภทไหน มี 12 คลาส ได้แก่ Battery, Biological, Brown-grass, Cardboard, Clothes, Green-Glass, Metal, Paper, Plastic, Shoes, Trash และ White-Glass โดยฝึกจากชุดข้อมูล garbage classification บน Kaggle เอาไปทำแอปช่วยแยกขยะได้ เช่น ถ่ายขวดแล้วบอกว่าควรทิ้งถังไหน>

## วิธีติดตั้งและการรันโปรแกรม
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python fashion.py
```

## รูปภาพผลการทำงาน
![ผลลัพธ์](images/result1.png)