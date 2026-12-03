---
name: system-development
description: มาตรฐานการพัฒนาระบบซอฟต์แวร์สากลแบบครบวงจร (Universal Full-Lifecycle System Development Pipeline) รองรับ AI Agent ทุกค่าย (Antigravity/Agy, OpenAI Codex/ChatGPT, Claude Code, Cursor, Windsurf, Aider, OpenHands ฯลฯ) ควบคุมด้วย State Machine และ Gate Locking ผ่านสคริปต์ pipeline_gate.py, การกำหนดภาษาเอกสาร .md ตามที่ผู้ใช้ต้องการตั้งแต่ขั้นแรก, การเลือก Tech Stack แบบถามก่อนพร้อมแนะนำตัวเลือก Zero-Dependency สำหรับ Dev, สถาปัตยกรรม Repository/Adapter Pattern ป้องกันการพึ่งพา Docker ในเครื่องพัฒนา, มาตรฐาน UX/UI ระดับสากล (Eight Aesthetic Anchors, 3-Tier Design Tokens & Content Discipline), สแกนความปลอดภัย OWASP และการตรวจรับคุณภาพ Multi-Role Review Gate
---

# Universal Full-Lifecycle System Development Pipeline (มาตรฐานสากลสำหรับ AI Agent ทุกค่าย)

## 🎯 Goal (เป้าหมายหลัก)
ขับเคลื่อนกระบวนการพัฒนาระบบซอฟต์แวร์ตั้งแต่เริ่มต้นจนถึงระดับ Production ให้มีคุณภาพสูงสุด มีหลักฐานการตัดสินใจที่โปร่งใส ตรวจสอบได้จริง (Evidence-Driven) ไร้ Error 100% และปลอดภัยตามมาตรฐานสากล โดยเป็น **Universal Standard (Platform-Agnostic)** ที่ไม่ยึดติดกับค่ายใดค่ายหนึ่ง รองรับทั้ง **Antigravity (Agy), OpenAI Codex/ChatGPT, Anthropic Claude Code, Cursor, Windsurf, Aider, Roo Code และ OpenHands**

> [!NOTE]
> สคริปต์จัดการสถานะและตรวจส่งมอบทำงานจากไฟล์ของ Skill นี้ งาน UI ใช้ [คู่มือ UI](references/ui-workflow.md) งานออกแบบโครงหน้าเพิ่ม [การทดลองครบทุกชุด](references/ui-matrix.md) เพื่อให้ตรวจได้ก่อน G2

---

## 🏗️ Architecture Flowchart & Feedback Loops

```mermaid
flowchart TD
    subgraph ARTIFACTS["Continuous State & Audit Trail (.pipeline/ จัดเก็บเป็นระเบียบ)"]
        A1["PROJECT_STATE.md (สถานะภาพรวม)"]
        A2["TASK_QUEUE.md (คิวงานย่อย)"]
        A3["DECISIONS.md (สถาปัตยกรรม ADR & Adapters)"]
        A4["PIPELINE_LOGS.md (บันทึกประวัติการพัฒนา)"]
        A5["ISSUES.md (ประเด็นที่พบและวิธีแก้)"]
        A6["TEST_RESULTS.md (ผลทดสอบ 100% Offline)"]
        A7["CHECKPOINT.json (State Machine & Gate Control)"]
    end

    S1["1.0 เก็บความต้องการ & เลือก Tech Stack<br>[หลักการสัมภาษณ์ Frontier Rounds Formula]"] -->|"สเปกและเทคโนโลยีชัดเจน"| S2["2.0 ออกแบบ Spec & สถาปัตยกรรม ADR<br>[ทฤษฎีสถาปัตยกรรม MVA & Adapter Pattern]"]
    
    S2 -->|"ส่งตรวจ"| S2_5["⭐ 2.5 ตรวจสอบข้อกำหนดเชิงลึก (Fresh-Eyes Spec Review)<br>[หลักการ Fresh-Eyes Blind Spot Audit 5 ด้าน]"]
    S2_5 -.->|"พบจุดคลุมเครือใน Spec"| S2
    S2_5 -->|"G1 อนุมัติสเปก"| S3{"แยกตามขอบเขตงาน UI"}

    S3 -->|"หน้าจอใหม่หรือเปลี่ยนโครงหลัก"| S3_MATRIX["3.0 ทำแบบทดลอง HTML 36 ชุด<br>หนึ่ง Skill ต่อกลุ่ม รวมสี่ Skill ต่อชุด"]
    S3_MATRIX --> S3_CHECK{"หลักฐานและไฟล์ครบ 36 ชุด?"}
    S3_CHECK -->|"มีชุดติดขัด"| S3_BLOCKED["บันทึกสาเหตุและทำชุดที่พร้อมต่อ"]
    S3_BLOCKED -.->|"กลับมาทำชุดที่ติดขัด"| S3_MATRIX
    S3_CHECK -->|"ตรวจครบ"| S3_PREVIEW["คัด 3–4 แบบตามความต่างของโครงหน้า<br>ทดสอบเส้นทางหลักใน preview.html"]
    S3_PREVIEW --> S3_GATE["G2 ส่ง matrix พร้อมต้นแบบ<br>รอเจ้าของงานเลือกรหัสและอนุมัติรุ่น"]
    S3_PREVIEW -.->|"ดีไซน์ขัดกับสเปก"| S2

    S3 -->|"แก้ UI เฉพาะจุด"| S3_SMALL["ใช้งาน frontend-design และ ui-ux-pro-max<br>ตรวจเฉพาะส่วนที่เปลี่ยน"]
    S3_SMALL --> S3_SMALL_GATE["ใช้ G2 ตามขอบเขตการตรวจ UI"]
    S3 -->|"งานไม่มี UI"| S3_WAIVE["บันทึกการยกเว้น G2 ตามรุ่นของขอบเขต"]

    S3_GATE -->|"อนุมัติ"| S3_5["3.5 วางชุดทดสอบล่วงหน้าแบบ TDD"]
    S3_SMALL_GATE --> S3_5
    S3_WAIVE --> S3_5

    S3_5 -->|"Test Cases พร้อม"| S4["4.0 พัฒนาโค้ดตาม Spec (Clean Code & Adapter Pattern)<br>[ห้ามรัน Docker บนเครื่องพัฒนาเด็ดขาด]"]
    S4 -.->|"พบจุดขัดแย้งกับ Spec"| S2
    
    S4 -->|"พัฒนาครบตาม Spec"| S5["5.0 รันชุดทดสอบอัตโนมัติ 100% Offline<br>[Unit / Integration / Edge Cases]"]
    S5 -.->|"พบข้อผิดพลาด / Test ไม่ผ่าน"| S4
    
    S5 -->|"ผ่านการทดสอบ 100%"| S6["6.0 ตรวจสอบความปลอดภัย & ช่องโหว่ (Security Audit)<br>[มาตรฐานสากล OWASP Top 10 & Static Audit]"]
    S6 -.->|"พบช่องโหว่ความปลอดภัย"| S4
    
    S6 -->|"ผ่านเกณฑ์ความปลอดภัย"| S6_5
    
    subgraph S6_5["⭐ 6.5 Multi-Role Review Gate (Checklist 6 บทบาท)"]
        R_ARCH["🏛️ Architect: ตรวจ Architecture & Zero-Docker"]
        R_DEV["💻 Developer: ตรวจ Code ตรง Spec & Clean Code"]
        R_QA["🧪 QA: ตรวจผลทดสอบ 100% Offline Test"]
        R_SEC["🛡️ Security: ตรวจความปลอดภัย ไร้ช่องโหว่ OWASP"]
        R_AUD["⚖️ Auditor: ตรวจ Visual Direction & Design System Scorecard"]
        ORCH["🎯 Orchestrator: ผู้ตัดสินใจชี้ขาด (Gatekeeper G3)"]
        
        R_ARCH --> ORCH
        R_DEV --> ORCH
        R_QA --> ORCH
        R_SEC --> ORCH
        R_AUD --> ORCH
    end
    
    ORCH -.->|"สถาปัตยกรรม/Spec ขัดแย้ง"| S2
    ORCH -.->|"UI/UX ไม่ผ่านเกณฑ์ Design System & Anchor Fidelity"| S3
    ORCH -.->|"Code / Logic ไม่ผ่านเกณฑ์"| S4
    ORCH -.->|"พบช่องโหว่ความปลอดภัย"| S6
    
    ORCH -->|"🔒 Gate G3: APPROVED_FOR_DELIVERY"| S7["7.0 ตรวจรับความพร้อมและส่งมอบงานระดับ Production<br>[รัน scripts/verify_delivery.py + สร้างคู่มือ README.md]"]
```

---

## ⚙️ Universal Execution Guidelines (นโยบายควบคุมพฤติกรรมทุกค่าย AI)

### 1. ความยืดหยุ่นตามขนาดของงาน (Proportional Workflow)
- **สำหรับงานสร้างระบบใหม่ หรือฟีเจอร์ขนาดใหญ่ (New System / Major Feature):** ดำเนินการครบทุกขั้นตอน 1.0 ถึง 7.0 และเคารพ Gate G1, G2, G3 อย่างเคร่งครัด
- **สำหรับงานแก้บั๊กเล็ก หรืองานปรับแต่งเฉพาะจุด (Small Bug Fix / Minor Task):**
  - อนุญาตให้ทำแบบย่อ: ประเมินงาน (Step 1-2) ➔ วาง Test (Step 3.5) ➔ แก้ไขโค้ด (Step 4.0) ➔ รันเทสท์ยืนยัน (Step 5.0) ➔ ตรวจความปลอดภัย (Step 6.0) ➔ สรุปงาน (Step 7.0)
  - งานแก้ UI เฉพาะจุดใช้ [คู่มือ UI](references/ui-workflow.md) ในขั้น 4.0 ตามขอบเขตที่แก้ รวมถึงข้อความหรือระยะห่าง
  - สำหรับงานที่ไม่มี UI ให้บันทึกการยกเว้น G2 ตามรุ่นของขอบเขตงาน เช่น

    ```bash
    python scripts/pipeline_gate.py request --gate G2 --revision backend-scope-v1
    python scripts/pipeline_gate.py waive --gate G2 --revision backend-scope-v1 --evidence "Backend-only fix: no UI changes"
    ```

---

### 2. การขออนุมัติและตรวจความสดของหลักฐาน (Evidence-Driven Gates)

1. **G1** อนุมัติสเปกและสถาปัตยกรรมก่อนผ่านขั้น 2.5
2. **G2** อนุมัติต้นแบบและทิศทาง UI ก่อนผ่านขั้น 3.0 ใช้การยกเว้นพร้อมเหตุผลสำหรับขอบเขตที่ไม่มี UI
3. **G3** บันทึกการอนุมัติจากผู้รับผิดชอบตรวจรับตาม `REVIEW_GATE.md` สำหรับอาร์ติแฟกต์ที่จะส่งมอบ ก่อนเข้าขั้น 7.0

ขอคำตัดสินสำหรับรุ่นที่ระบุด้วย `request --subject` โดยให้พาธไฟล์สัมพัทธ์กับโปรเจกต์ CLI จะคำนวณ SHA-256 ให้ หรือใช้ `request --revision` เมื่อมีรหัสอ้างอิงคงที่จากระบบอื่น เช่น commit SHA หรือ digest ของอาร์ติแฟกต์ จดรุ่นที่แสดงในผล `request` หรือ `status` แล้วใช้รุ่นนั้นตอนบันทึกคำตัดสิน ตัวอย่างคำสั่ง G1

```bash
python scripts/pipeline_gate.py request --gate G1 --subject docs/SPEC.md
python scripts/pipeline_gate.py approve --gate G1 --revision "REVISION_FROM_REQUEST" --approver "Project owner" --evidence "Approval reference for this spec revision"

# ตัวอย่าง G3 เมื่อระบบ build ระบุ digest ของอาร์ติแฟกต์
python scripts/pipeline_gate.py request --gate G3 --revision "sha256:ARTIFACT_DIGEST"
python scripts/pipeline_gate.py approve --gate G3 --revision "sha256:ARTIFACT_DIGEST" --approver "Release owner" --evidence "Sign-off reference for this artifact"
```

ใช้ `--approver` และ `--evidence` จากการอนุมัติจริง สคริปต์ตรวจว่ารุ่นตรงกับคำขอ และบันทึกผู้อนุมัติกับแหล่งอ้างอิง ส่วนความถูกต้องของคำอนุมัติให้ยืนยันจากแหล่งต้นทาง

เมื่อไฟล์ที่ผูกไว้เปลี่ยนหรือหาย `status` จะแสดง `STALE` และผลเดิมจะผ่าน `advance` หรือ `validate` ในขั้นที่ต้องใช้ Gate นั้นไม่ได้ ให้รัน `request` อีกครั้งเพื่อเปิดตรวจรุ่นใหม่เฉพาะ Gate ที่ได้รับผล สำหรับรุ่นภายนอก ให้เปิดคำขอด้วยรหัสรุ่นใหม่ทันทีที่เรื่องที่อนุมัติมีการเปลี่ยนแปลง ก่อนส่งมอบให้รัน `validate` กับ checkpoint ของโปรเจกต์ปัจจุบัน

Checkpoint schema 2 ยังอ่านได้และเก็บประวัติเดิมไว้ ให้เปิดคำขอใหม่สำหรับรายการเดิมที่ขาดรุ่นหรือผู้อนุมัติ การบันทึกคำขอจะอัปเดตเป็น schema 3

---

### 3. นโยบายการสัมภาษณ์ความต้องการและภาษาของเอกสารในขั้นที่ 1.0 (Intake & Documentation Language Protocol) 📝

> [!IMPORTANT]
> **การถามภาษาของเอกสาร (.md Documentation Language):**
> ในขั้นตอนที่ 1.0 (Intake) ก่อนเริ่มสร้างหรือสรุปเอกสารใดๆ Agent **ต้องถามผู้ใช้เสมอว่าต้องการให้เอกสาร Markdown (.md) ทั้งหมดในโปรเจกต์เป็นภาษาใด**
> 
> รูปแบบคำถามมาตรฐาน:
> ```markdown
> ท่านต้องการให้จัดทำเอกสารและรายงาน Markdown (.md) ทั้งหมดในโปรเจกต์เป็นภาษาใดครับ?
> 1. (Recommended) ภาษาไทย - สำหรับทีมงานคนไทย อ่าน เข้าใจ และตรวจรับได้สะดวกรวดเร็ว
> 2. ภาษาอังกฤษ (English) - สากล เหมาะสำหรับทีมงานนานาชาติ หรือ Open Source
> 3. สองภาษา (Bilingual: ไทย / English) - สรุปสาระสำคัญเป็นสองภาษาควบคู่กัน
> ```
> 
> **กฎการบังคับใช้ภาษาอย่างคงเส้นคงวา (Strict Language Consistency):**
> 1. เมื่อผู้ใช้เลือกภาษาแล้ว ให้บันทึกค่าลงในหัวข้อ `## ข้อมูลโครงการ & ภาษาเอกสาร` ของไฟล์ `.pipeline/PROJECT_STATE.md` ทันที
> 2. เอกสาร Markdown ทุกไฟล์ที่สร้างขึ้นตลอดทั้ง Pipeline ต้องยึดถือภาษาที่เลือกอย่างเคร่งครัด 100%:
>    - เอกสารติดตามสถานะใน `.pipeline/` (`PROJECT_STATE.md`, `TASK_QUEUE.md`, `DECISIONS.md`, `DESIGN_SYSTEM.md`, `REVIEW_GATE.md`, `PIPELINE_LOGS.md`, `ISSUES.md`, `TEST_RESULTS.md`)
>    - เอกสารส่งมอบในโปรเจกต์ (`README.md`, คู่มือการติดตั้ง/รันระบบ, API Specs ฯลฯ)
> 3. กรณีเลือกภาษาไทย: ให้ใช้ภาษาไทยเป็นหลักในการอธิบาย Flow, Spec, Checklists แต่ศัพท์เทคนิคสากล (เช่น Adapter Pattern, Zero-Docker, Endpoints) สามารถทับศัพท์หรือใส่วงเล็บภาษาอังกฤษกำกับได้

---

### 4. นโยบาย Environment & Docker Guardrails (Zero-Docker Dev Policy) 🛡️

> [!CAUTION]
> **กฎเหล็กเรื่อง Docker และ External Services บนเครื่องพัฒนา:**
> Agent ทุกค่าย **ห้ามรันคำสั่ง Docker หรือสั่งเปิด Container ในเครื่องของผู้ใช้โดยพลการเด็ดขาด!**

1.  **การเลือก Tech Stack ในขั้นที่ 1.0 (ถามก่อนเสมอ พร้อมตัวเลือกง่ายสุด):**
    *   ต้องถามผู้ใช้เสมอว่าต้องการใช้ Tech Stack ใด และ **ต้องใส่ `(Recommended)` หน้าตัวเลือกที่ง่ายที่สุดและเป็น Zero-Dependency** (เช่น SQLite, In-Memory, File-based, Vanilla Web หรือ Lightweight Node.js) เพื่อให้เริ่มพัฒนาและรันเทสท์ได้ทันที
2.  **สถาปัตยกรรม Repository / Adapter Pattern ในขั้นที่ 2.0:**
    *   หากผู้ใช้เลือก Production Stack ที่พึ่งพา External Service (เช่น PostgreSQL, Supabase, Redis) ตัวโค้ด **ต้องแยก Domain Interface ออกจาก Data Access Layer**
    *   ต้องเตรียม **Dev/Test Mock Adapter** (In-Memory หรือ SQLite) เสมอ เพื่อให้รันชุดทดสอบในเครื่องได้แบบ **100% Offline**
3.  **Prohibited Commands (ชุดคำสั่งต้องห้ามในเครื่อง Dev):**
    *   🚫 **ห้ามรันเด็ดขาดในขั้นตอนที่ 1.0 ถึง 6.5:** `docker`, `docker compose`, `docker-compose`, `podman`, `supabase start`, `supabase db reset`, `minikube`
    *   ชุดคำสั่งทดสอบ (`npm test`, `pytest`, `cargo test`) ต้องชี้ไปยัง **Mock Adapter** เพื่อให้รันเสร็จสมบูรณ์ได้ทันทีโดยไม่ต้องเปิด Background Daemon
4.  **การส่งมอบ Production Config ในขั้นที่ 7.0:**
    *   Agent **ได้รับอนุญาตให้สร้างไฟล์ Config** สำหรับการขึ้น Production ได้ เช่น `Dockerfile`, `docker-compose.yml`, `.env.example` เพื่อให้ลูกค้านำไป Deploy บน Server ได้สะดวก แต่ **ห้าม Agent สั่งรันคำสั่ง Docker นั้นบนเครื่องเด็ดขาด**

---

### 5. การใช้ Skill ในงานออกแบบและพัฒนา UI

- **งานออกแบบโครงหน้า** เพิ่มหน้าจอหรือเปลี่ยนการจัดวางและเส้นทางหลัก ใช้ [การทดลองครบทุกชุด](references/ui-matrix.md) ในขั้น 3.0 ทำแบบทดลอง HTML ครบ 36 ชุดด้วย Skill สี่ตัวต่อชุด แล้วคัด 3–4 แบบมาให้กดทดสอบจริง
- **งานแก้ UI เฉพาะจุด** ใช้ `frontend-design` และ `ui-ux-pro-max` ตาม [คู่มือ UI](references/ui-workflow.md) ในขั้น 4.0 และบันทึกสิ่งที่ใช้ตามขอบเขตที่แก้

#### 1. เปิดใช้ Skill และนำผลไปใช้

ใช้คำศัพท์ตาม [glossary](CONTEXT.md) Agent หลักรับผิดชอบการใช้ Skill และการตรวจผลงาน งานออกแบบโครงหน้าให้ทำชุดอื่นต่อได้เมื่อชุดใดติดขัด เก็บสาเหตุไว้ใน matrix และรอให้ครบ 36 ชุดก่อนเสนอ G2 งานแก้เฉพาะจุดใช้แนวทางสำรองตามคู่มือ UI ได้เมื่อแหล่งใดใช้ไม่ได้

#### 2. ข้อกำหนดของ Interactive Prototype (`preview.html`)
*   **เปรียบเทียบแนวทางออกแบบในหน้าเดียว (3–4 ตัวเลือก):**
    *   สลับดูได้ทันทีในเบราว์เซอร์ ให้ทุกตัวเลือกใช้ข้อมูลตัวอย่าง งานหลัก และเกณฑ์รับงานชุดเดียวกัน
    *   แต่ละตัวเลือกต่างกันอย่างน้อยสองด้าน โดยอย่างน้อยหนึ่งด้านเป็นการจัดกลุ่มหรือตำแหน่งของงานหลัก ลำดับความสำคัญของข้อมูล หรือรูปแบบนำทาง ตรวจจากโครงหน้าที่ใช้สีและฟอนต์กลางตาม [คู่มือ UI](references/ui-workflow.md)
    *   ใช้ `data-theme` หรือคลาสในการสลับได้ ให้ตัวเลือกเปลี่ยนโครงหน้าและการจัดวางตามที่ออกแบบ พร้อมใช้ 3-Tier Design Tokens กับทิศทางภาพของแต่ละแบบ
*   **พฤติกรรมในต้นแบบ:**
    *   เลือกคอมโพเนนต์จากงานที่ผู้ใช้ทำจริงใน Spec เช่น ตารางเมื่อเทียบหลายรายการ หรือรายละเอียดแบบต่อเนื่องเมื่ออ่านทีละรายการ
    *   มี Interactive States ครบทั้ง Default, Hover, Active, Focus-visible, และ Disabled
    *   เป็น Responsive Design ที่มี Meta Viewport และปุ่มสัมผัสไม่ต่ำกว่า 44x44px บน Mobile

#### 3. เอกสารสถาปัตยกรรมดีไซน์ (`.pipeline/DESIGN_SYSTEM.md`)
*   บันทึกแหล่งที่ใช้และการตัดสินใจที่นำไปใช้กับ UI จริง งานออกแบบโครงหน้าอ้างไฟล์ matrix รายชื่อที่คัด และผลเปรียบเทียบ ส่วนงานเฉพาะจุดใช้สรุปสั้น ๆ ตาม [ตัวอย่างบันทึก](references/ui-workflow.md)
*   บันทึกสเปกของ Design System ที่สร้างขึ้นอย่างเป็นระบบสำหรับทุกธีมที่มีให้เลือก:
    *   **แต่ละแนวทาง:** บันทึกงานหลัก โครงหน้า ความต่างเชิงโครงสร้าง และเหตุผลว่าทำไมเหมาะกับผู้ใช้ จึงระบุ Anchor และชุดสี
    *   **Primitive Tokens:** ชุดสีดิบ, ฟอนต์หลัก/ฟอนต์รอง, สเกล Spacing (ฐาน 4px/8px)
    *   **Semantic Tokens:** การแมปสีพื้นหลัง, ตัวอักษร, ขอบ, และสีแจ้งเตือนตามบริบทของแต่ละธีม
    *   **Component Tokens:** ตัวแปรเฉพาะของปุ่ม, การ์ด, อินพุต
    *   **Anti-Patterns Avoided:** สรุปข้อผิดพลาดทาง UX ที่ได้รับการป้องกันตามหลักการ

#### 4. วินัยด้านเนื้อหา (Content Discipline จาก frontend-design)
*   🚫 **ห้ามสร้างข้อมูลตัวเลขหลอก (No Fake Telemetry / Personas):** ห้ามแต่งเลข fake frequency `59.998 Hz` หรือ session ปลอมเพื่อให้หน้าจอไม่ว่าง
*   🚫 **ห้ามใส่คำโปรยขยะ (No Filler Labels):** ตัด Subtitle ตัวพิมพ์ใหญ่ mono-caps ไร้สาระ (`SECURE OPERATOR LAYER`) หรือคอมเมนต์โค้ดปลอม (`// INTELLIGENCE MODULE`)
*   ✅ **ใช้ Standard Copy สำหรับ Action มาตรฐาน:** ใช้ `Next`, `Save`, `Remember me` ห้ามประดิษฐ์คำแปลก
*   ✅ **ใช้ Real Inline SVG Icons เท่านั้น:** ห้ามใช้ Emoji (🚀, 💡, 📊) หรือ Unicode Glyphs (▣, ◊) แทนไอคอนหลัก
*   🚫 **Zero AI-Slop Register:** ตัดคำศัพท์ AI Cliché (*showcase, seamless, delve, tapestry, foster, intricate, vibrant*) และไม่ใช้ Em Dash (`—`) พร่ำเพรื่อ

#### 5. รายงานการตรวจรับและ Gate G2 Protocol
*   เมื่อสร้าง `preview.html` และ `.pipeline/DESIGN_SYSTEM.md` เสร็จสิ้น **Agent ต้องพิมพ์รายงาน `🎨 Visual Direction & Design System Audit Report` ในแชทเสมอ** ระบุ:
    *   ความต่างของโครงหน้าในแต่ละแนวทาง และผลต่อการทำงานหลักของผู้ใช้ พร้อม Anchor สี และฟอนต์
    *   ผลตรวจ Content Discipline และ Accessibility (WCAG AA Contrast)
*   **หยุดรอการอนุมัติ Gate G2 จากผู้ใช้:** งานออกแบบโครงหน้าเปิดคำขอพร้อม `--ui-matrix` ตาม [คู่มือครบ 36 ชุด](references/ui-matrix.md) หลังตรวจครบ ให้ผู้ใช้ลองเส้นทางหลักใน `preview.html` แล้วเลือกรหัสต้นแบบหนึ่งตัว

---

## 🔒 การจัดการไฟล์สถานะอย่างเป็นระเบียบ (.pipeline/)

เพื่อไม่ให้ไฟล์สถานะของ AI มากองรกปะปนกับซอร์สโค้ดหลักใน Root Directory:
- เอกสารสถานะทั้ง 7 ไฟล์จะถูกจัดเก็บอย่างเป็นระเบียบไว้ภายในโฟลเดอร์ **`.pipeline/`**
- ควบคุมการอัปเดตและตรวจสอบสถานะผ่านสคริปต์กลาง:
  ```bash
  python scripts/pipeline_gate.py status
  python scripts/pipeline_gate.py advance --step 2.0 --evidence "Requirements verified"
  ```
- เมื่อต้องการตรวจรับความพร้อมก่อนส่งมอบงานในขั้นที่ 7.0 ให้รัน:
  ```bash
  python scripts/security_audit.py .
  python scripts/verify_delivery.py .
  ```
- เมื่อต้องส่งออกแพ็กเกจ ให้สร้าง `release-files.txt` แบบ UTF-8 ใน root ของโปรเจกต์ ใช้พาธสัมพัทธ์จาก root ทีละไฟล์ ใช้ `/` เป็นตัวคั่น และใช้ชื่อไฟล์โดยตรง ตัวอย่าง

  ```text
  README.md
  dist/index.html
  dist/assets/app.js
  .env.example
  ```

  ```bash
  python scripts/verify_delivery.py . --export-release ./release-package
  ```

  ใช้ `--manifest FILE` เมื่อเก็บรายการไว้ที่อื่น โดยพาธสัมพัทธ์ของ manifest อิงโฟลเดอร์โปรเจกต์ สคริปต์ยอมรับบรรทัดว่างและคอมเมนต์ที่ขึ้นต้นด้วย `#` และปฏิเสธพาธออกนอกโปรเจกต์ ลิงก์ `.env` ไฟล์ credential ที่รู้จัก และไฟล์สถานะภายใน แพ็กเกจถูกคัดลอกจากรายการนี้ไปตรวจในโฟลเดอร์ชั่วคราว และเผยแพร่ไปยังปลายทางใหม่เมื่อการตรวจโปรเจกต์และแพ็กเกจผ่าน

---

## 🚀 คำแนะนำการติดตั้งสำหรับโปรเจกต์ใหม่ (Universal Discovery Manifests)

เมื่อสร้างโปรเจกต์ใหม่ ให้สร้าง Manifests 3 ไฟล์เพื่อชี้เป้าให้ AI Agent ทุกค่ายตรวจพบมาตรฐานนี้ทันที:
1.  **`AGENTS.md`** (สำหรับ Antigravity, OpenAI Codex, Roo Code, Aider)
2.  **`CLAUDE.md`** (สำหรับ Anthropic Claude Code)
3.  **`.cursorrules`** (สำหรับ Cursor และ Windsurf)

โดยระบุเนื้อหาเดียวกัน:
```markdown
# Project Engineering Standards
โปรเจกต์นี้ปฏิบัติตาม **Universal Full-Lifecycle System Development Pipeline**:
1. อ่านข้อกำหนดใน `system-development/SKILL.md` อย่างเคร่งครัด
2. บันทึกและควบคุม State ผ่าน `scripts/pipeline_gate.py` (สถานะเก็บใน `.pipeline/`)
3. เคารพ Gate G1 (Spec), G2 (Design), G3 (Review) โดยต้องมีหลักฐานอนุมัติจากผู้ใช้จริง
4. ยึดหลัก Zero-Docker Dev Policy: รันทดสอบผ่าน Mock Adapter แบบ 100% Offline
5. ปฏิบัติตาม Visual Direction (8 Anchors), 3-Tier Design Tokens และ Content Discipline ในการออกแบบ UI
6. ถามภาษาเอกสาร Markdown (.md) ในขั้นที่ 1.0 (ไทย/English/Bilingual) และใช้ภาษานั้นอย่างคงเส้นคงวาทั้งหมด
7. รัน `scripts/security_audit.py` และ `scripts/verify_delivery.py` ให้ผ่านก่อนส่งมอบงาน
```
