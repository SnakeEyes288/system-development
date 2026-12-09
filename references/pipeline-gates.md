# Gate และ checkpoint

รัน `python "<skill-dir>/scripts/pipeline_gate.py" status` จาก root ของโครงการ ใช้ผลสั้นนี้เพื่อตรวจขั้นและรุ่นของ Gate เมื่อเริ่มทำงานต่อ อ่านหลักฐานฉบับเต็มเฉพาะ Gate ที่กำลังพิจารณา

| Gate | หลักฐานที่ผูกกับรุ่น |
| --- | --- |
| G1 ก่อนผ่าน 2.5 | สเปกและการตัดสินใจด้านสถาปัตยกรรม |
| G2 ก่อนผ่าน 3.0 | รุ่นของต้นแบบที่ผู้ใช้ได้ลอง |
| G3 ก่อนผ่าน 6.5 | อาร์ติแฟกต์ส่งมอบที่ผู้รับผิดชอบตรวจจาก `REVIEW_GATE.md` |

## เปิดคำขอและบันทึกผล

ใช้ `request --subject` กับพาธไฟล์สัมพัทธ์จาก root โครงการ สคริปต์จะผูก SHA-256 ของไฟล์ ใช้ `request --revision` สำหรับรหัสที่ระบบภายนอกออกให้ เช่น commit SHA หรือ digest อาร์ติแฟกต์ หากเปิดคำขอไว้แล้ว ให้ดูรุ่นจาก `status` และใช้อ้างอิงเดิมจนกว่าสิ่งที่ตรวจจะเปลี่ยน

```text
python "<skill-dir>/scripts/pipeline_gate.py" request --gate G1 --subject docs/SPEC.md
python "<skill-dir>/scripts/pipeline_gate.py" approve --gate G1 --revision "REVISION_FROM_REQUEST" --approver "Project owner" --evidence "Approval reference"
python "<skill-dir>/scripts/pipeline_gate.py" request --gate G3 --revision "sha256:ARTIFACT_DIGEST"
```

เมื่อผู้อนุมัติให้คำตัดสินจริง ให้ใช้รุ่นที่สคริปต์แสดงและบันทึกชื่อผู้อนุมัติกับแหล่งอ้างอิง สำหรับ G2 ใช้ request --gate G2 --subject prototype.html เมื่อเป็นต้นแบบไฟล์เดียว หรือใช้ --revision กับรหัส build หรือ commit สำหรับต้นแบบหลายไฟล์ แล้ว approve รุ่นนั้นพร้อมผู้อนุมัติและหลักฐานจริง

ถ้า checkpoint เดิมอ้างคลังหรือ matrix ให้เก็บประวัติไว้ แล้วเปิดคำขอ G2 ใหม่สำหรับต้นแบบปัจจุบัน หากต้องตรวจยืนยันหลักฐานเดิม ให้ใช้ Skill รุ่นที่สร้าง checkpoint นั้น

## ยกเว้น G2 เมื่อไม่มี UI

```text
python "<skill-dir>/scripts/pipeline_gate.py" request --gate G2 --revision backend-scope-v1
python "<skill-dir>/scripts/pipeline_gate.py" waive --gate G2 --revision backend-scope-v1 --evidence "Backend-only fix: no UI changes"
```

ใช้รหัสขอบเขตจริงและบันทึกเหตุผลในโครงการที่ใช้ checkpoint เมื่อมี G2 ของขอบเขตนี้ให้จัดการ ใช้แหล่งหลักฐานเดิมสำหรับขอบเขตและรุ่นที่ผ่านอยู่แล้ว

## ขยับขั้นและตรวจความสด

```text
python "<skill-dir>/scripts/pipeline_gate.py" advance --step 2.0 --evidence "Requirements verified"
python "<skill-dir>/scripts/pipeline_gate.py" validate
```

ถ้าไฟล์ที่ผูกไว้เปลี่ยนหรือหาย `status` จะแสดง `STALE` และ Gate นั้นจะขวาง `advance` หรือ `validate` ในขั้นที่ต้องใช้ ให้เปิดคำขอรุ่นใหม่เฉพาะ Gate ที่ได้รับผล สำหรับรุ่นจากภายนอก ให้เปิดคำขอด้วยรหัสใหม่เมื่อสิ่งที่อนุมัติเปลี่ยน

Checkpoint schema 2 ยังอ่านได้และเก็บประวัติเดิม เปิดคำขอใหม่สำหรับรายการเดิมที่ขาดรุ่นหรือผู้อนุมัติ การบันทึกคำขอจะอัปเดตเป็น schema 3
