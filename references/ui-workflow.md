# ออกแบบ สร้าง และตรวจ UI

ทุกงานที่เปลี่ยนสิ่งที่ผู้ใช้เห็นหรือโต้ตอบต้องใช้สาม Skill ตามลำดับนี้ รวมถึงแก้คำและระยะห่าง งานเล็กใช้ข้อสังเกตและหลักฐานสั้น ๆ สำหรับจุดที่เปลี่ยน งานใหญ่ตรวจทั้งเส้นทาง

1. **ui-ux-pro-max ก่อนออกแบบ** เปิด Skill แล้วใช้แนวทางหรือค้นข้อมูลเฉพาะเรื่อง ระบุว่าใครกำลังทำอะไร ต้องเห็นข้อมูลใด และพลาดตรงไหนได้ ใช้คำศัพท์ของโปรเจกต์และกำหนดสิ่งที่จะตรวจบนหน้าจอ
2. **frontend-design ตอนสร้างหน้า** เปิด Skill แล้วสร้างต้นแบบหรือแก้หน้าจริงตามเส้นทางนั้น ใช้ข้อมูลและคำของโปรเจกต์ รักษารูปแบบเดิมเมื่อเหมาะสม ออกแบบลำดับภาพ การจัดวาง และพฤติกรรมบนมือถือให้สัมพันธ์กับงาน ถ้าใช้ข้อมูลจำลองให้บอกว่าส่วนไหนจำลอง
3. **impeccable เมื่อมีหน้าให้ลอง** เปิด Skill แล้วตรวจหน้าที่รันได้ ลองงานหลัก การใช้คีย์บอร์ด การอ่านปุ่มและข้อความ และขนาดจอที่ได้รับผล ใช้ critique หรือ audit ตามประเด็น แก้จุดที่พบแล้วตรวจซ้ำ บันทึกสิ่งที่เห็นจริง

ตัวอย่างงานแก้คำบนปุ่ม ให้ช่วงแรกตรวจว่าคำตรงกับผลของการกด ช่วงที่สองแก้ label ใน component เดิม และช่วงที่สามลองกดปุ่ม ตรวจชื่อที่อ่านได้กับการตัดบรรทัดบนมือถือ

เมื่อถึง G2 ให้ผู้ใช้ลองต้นแบบของงานนี้และอนุมัติรุ่นที่ตรวจจริงตาม [คู่มือ Gate](pipeline-gates.md) สำหรับต้นแบบหลายไฟล์ให้ใช้รหัส build หรือ commit ที่ครอบคลุมทั้งหน้ากับทรัพยากรประกอบ จดสั้น ๆ ว่าแต่ละ Skill มีผลต่อการตัดสินใจหรือการตรวจอะไร ระบุหน้าจอ สิ่งที่ลอง และผลที่เห็นจริง ถ้าตรวจไม่ได้ให้ระบุข้อจำกัด ใช้ [เทมเพลตหลักฐาน](artifact-templates.md) เมื่อต้องทำรายงาน

## เมื่อ Skill ขาด

ตรวจตำแหน่งติดตั้งของ Agent ก่อน สำหรับ ui-ux-pro-max ตรวจ `scripts/search.py` และ `data/` ด้วย ติดตั้งเฉพาะตัวที่ขาดเมื่อได้รับสิทธิ์ หากยังใช้ Skill ใดไม่ได้ ให้แจ้งช่วงที่ค้างและสาเหตุ กลับมาทำช่วงนั้นก่อนถือว่างาน UI ครบ

### ติดตั้งในโปรเจกต์สำหรับ Codex

รันจาก root ของโปรเจกต์ โดยใช้ Node.js 22.20 ขึ้นไปสำหรับชุดคำสั่งนี้ บน Windows PowerShell ใช้ `npx.cmd` ได้หากเรียก `npx.ps1` ไม่ได้ หลังติดตั้งให้ตรวจ `.agents/skills/<ชื่อ Skill>/SKILL.md` ในโปรเจกต์

```shell
npx --yes skills add Ilm-Alan/frontend-design --skill frontend-design --agent codex --yes
npx --yes ui-ux-pro-max-cli init --ai codex
npx --yes skills add pbakaus/impeccable --skill impeccable --agent codex --yes
```

สำหรับ Impeccable ให้ตรวจ `.agents/skills/impeccable/SKILL.md` และไฟล์ `reference/critique.md` กับ `reference/audit.md` ใต้โฟลเดอร์เดียวกัน เลือกเฉพาะ Skill ชื่อ `impeccable` เพื่อให้แต่ละขั้นใช้สกิลที่กำหนดไว้ [วิธีติดตั้งจากผู้พัฒนา](https://impeccable.style/#install)

เลือก `frontend-design` ของ Ilm-Alan เพราะเป็นฉบับ Eight Aesthetic Anchors ที่กระบวนการนี้อ้างถึง ผู้ดูแล repo มีคำสั่ง Git clone สำหรับ Codex, Claude Code และ Gemini CLI ด้วย สำหรับ Agent อื่นให้ใช้ชื่อ Agent ที่เครื่องมือติดตั้งรองรับและตรวจตำแหน่งที่คำสั่งรายงาน [frontend-design](https://github.com/Ilm-Alan/frontend-design#install) · [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill#installation) · [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill)

คำสั่งติดตั้งใช้เครือข่าย ส่วนการค้น `ui-ux-pro-max` ใช้ Python 3 และข้อมูลบนเครื่อง หากมี Python Launcher บน Windows ให้ใช้ `py -3` เป็นตัวรันได้ [ข้อกำหนดของ UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill#prerequisites)
