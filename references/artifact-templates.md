# Artifact Templates & Quality Standards

เอกสารอ้างอิงรวบรวมโครงสร้างไฟล์สถานะระหว่างการพัฒนา (Continuous State Artifacts) และตารางตรวจสอบคุณภาพก่อนส่งมอบ (Scorecards) ที่จัดเก็บอย่างเป็นระเบียบในโฟลเดอร์ `.pipeline/`

---

## 1. โครงสร้าง `CHECKPOINT.json` (State Machine & Gate Control)

ใช้ควบคุมสถานะการพัฒนา บันทึกหลักฐานการตัดสินใจของมนุษย์ และป้องกันการข้ามขั้นตอน:

```json
{
  "schema_version": 3,
  "project_name": "earth-climate-monitor",
  "current_step": "3.0",
  "gates": {
    "G1": {
      "status": "APPROVED",
      "revision": "spec-v2",
      "subject": null,
      "approver": "Project owner",
      "evidence": "User approved Architecture and ADR-001 to ADR-004 in chat 2026-11-12",
      "updated_at": "2026-11-12T13:08:25Z"
    },
    "G2": {
      "status": "PENDING",
      "revision": "prototype-v1",
      "subject": null,
      "evidence": null,
      "updated_at": "2026-11-12T13:10:30Z"
    },
    "G3": {
      "status": "NOT_REQUESTED",
      "evidence": null,
      "updated_at": "2026-11-12T13:10:30Z"
    }
  },
  "selected_design": null,
  "history": [
    {
      "action": "INIT",
      "step": "1.0",
      "evidence": "Pipeline initialized",
      "timestamp": "2026-11-12T12:58:00Z"
    },
    {
      "action": "APPROVE_GATE",
      "gate": "G1",
      "revision": "spec-v2",
      "subject": null,
      "approver": "Project owner",
      "design": null,
      "evidence": "User approved Architecture and ADR-001 to ADR-004 in chat",
      "timestamp": "2026-11-12T13:08:25Z"
    }
  ],
  "updated_at": "2026-11-12T13:10:30Z"
}
```

- **สถานะของ Gate ที่รองรับ:**
  - `NOT_REQUESTED`: ยังมาไม่ถึง Gate นี้
  - `PENDING`: กำลังหยุดรอคำตัดสินใจและหลักฐานอนุมัติจากผู้ใช้
  - `APPROVED`: บันทึกคำอนุมัติที่ระบุ `revision`, `approver` และ `evidence`
  - `WAIVED`: ยกเว้นเฉพาะ G2 โดยระบุรุ่นของขอบเขตและเหตุผล เช่น งาน Backend/CLI ไม่มี UI

เมื่อใช้ `--subject` ฟิลด์ `subject` เป็นพาธของไฟล์ในโปรเจกต์ และ `revision` เป็น SHA-256 ของไฟล์นั้น `status` จะแสดง `STALE` เมื่อผลเดิมใช้ไม่ได้กับรุ่นปัจจุบัน การเปิดตรวจใหม่บันทึกคำตัดสินเดิมไว้ใน `history`

---

## 1b. โครงสร้าง `.pipeline/PROJECT_STATE.md` (สถานะภาพรวมและภาษาเอกสาร)

```markdown
# ภาพรวมสถานะโครงการ (Project State)

## 1. ข้อมูลโครงการ & นโยบายภาษาเอกสาร (Project Info & Language Protocol)
- **ชื่อโครงการ (Project Name):** [ระบุชื่อระบบ เช่น Earth Climate Monitor]
- **เป้าหมายหลัก (Core Objective):** [อธิบายวัตถุประสงค์สั้นกระชับ 1-2 ย่อหน้า]
- **ภาษาของเอกสาร (Documentation Language):** [ภาษาไทย / English / สองภาษา (Bilingual)]
  > *หมายเหตุ: บันทึกจากการถามผู้ใช้ในขั้นที่ 1.0 และใช้ภาษานี้อย่างเคร่งครัดและสม่ำเสมอกับเอกสาร .md ทุกไฟล์ในโครงการ*
- **สถานะขั้นตอนปัจจุบัน (Current Step):** [เช่น 1.0 (Intake) / 2.0 (Spec & ADR)]
- **Tech Stack ที่เลือก:** [เช่น Node.js + SQLite (Zero-Dependency) หรือ In-Memory Adapter]

## 2. สรุปสถานะ Gate Locks (Human Approval Gates)
- **Gate G1 (Architecture & Spec Approval):** [NOT_REQUESTED / PENDING / APPROVED]
- **Gate G2 (Visual Direction & Design Selection):** [NOT_REQUESTED / PENDING / APPROVED / WAIVED]
- **Gate G3 (Multi-Role Production Delivery Sign-off):** [NOT_REQUESTED / PENDING / APPROVED]

## 3. ขอบเขตความต้องการหลัก (Key Functional Requirements)
1. [Requirement 1]
2. [Requirement 2]
3. [Requirement 3]

## 4. ข้อกำหนดที่อยู่นอกขอบเขต (Non-Goals & Out of Scope)
- [ข้อกำหนดที่ตัดออกหรือยังไม่ทำในเฟสนี้]
```

---

## 2. โครงสร้าง `Visual Direction & Design System Audit Report` (แสดงในแชทที่ขั้นที่ 3.0)

ทั้งรายงานนี้และ `REVIEW_GATE.md` ใช้สถานะ **ผ่าน**, **ไม่ผ่าน**, **ยังไม่ได้ตรวจ** หรือ **ไม่เกี่ยวข้อง** ใช้ **ผ่าน** เมื่อมีหลักฐานจากรุ่นที่ตรวจ เช่น คำสั่งและผลทดสอบ หรือการกด Tab ถึงปุ่มพร้อมเห็นกรอบโฟกัส ระบุเหตุผลเมื่อใช้ **ไม่เกี่ยวข้อง** และระบุข้อจำกัดเมื่อยังตรวจไม่ได้ งานเล็กใช้หนึ่งบรรทัดต่อข้อที่ตรวจหรือค้างอยู่ได้

```markdown
### 🎨 รายงานตรวจสอบคุณภาพการออกแบบ UX/UI (Visual Direction & Design System Audit)
- **ดินแดนศิลปะที่เลือก (Chosen Anchor):** [Swiss / Industrial / Brutalist / Retro-Futuristic / Aurora / Organic / Lo-Fi / Chaotic]
- **อัตลักษณ์เฉพาะตัว (Differentiator):** [ระบุลูกเล่น Layout, ท่วงท่า Typography, หรือ Material Treatment เฉพาะตัวอย่างน้อย 1 อย่าง]
- **ระบบ 3-Tier Design Tokens:**
  - *Primitive Tokens:* [ค่าสีดิบ, ฟอนต์หลัก/รอง, สเกล Spacing 4px/8px]
  - *Semantic Tokens:* [การแมปสีพื้นหลัง, สีตัวอักษร, และสีขอบตามบทบาท]
  - *Component Tokens:* [ค่าตัวแปรเฉพาะปุ่ม, การ์ด, อินพุต]
- **ต้นแบบที่ตรวจ** [พาธหรือรุ่น หน้าจอ และงานหลักที่ลอง]

| สิ่งที่ตรวจ | สถานะ | หลักฐานหรือเหตุผล |
| --- | --- | --- |
| ลองงานหลักและกรณีที่อาจทำพลาด | ยังไม่ได้ตรวจ | — |
| ความชัดเจนของคำและปุ่ม | ยังไม่ได้ตรวจ | — |
| การเข้าถึงและสถานะที่เกี่ยวข้อง | ยังไม่ได้ตรวจ | — |
| การแสดงผลตามขนาดจอที่ได้รับผล | ยังไม่ได้ตรวจ | — |
```

---

## 2b. โครงสร้าง `.pipeline/DESIGN_SYSTEM.md` (จัดเก็บในขั้นตอนที่ 3.0)

```markdown
# Design System Architecture

## 1. แนวทางภาพและโครงหน้าจอ
- **ต้นแบบ:** [รุ่น งานหลัก ข้อมูลที่ต้องเห็น และเหตุผลของการจัดวาง]

## 2. 3-Tier Design Tokens
### Tier 1: Primitive Tokens
- `--color-slate-900: #0f172a;`
- `--font-sans: 'Inter', sans-serif;`
- `--font-mono: 'JetBrains Mono', monospace;`
- `--space-unit: 4px;`

### Tier 2: Semantic Tokens
- `--color-bg-surface: ...;`
- `--color-text-main: ...;`
- `--color-accent: ...;`
- `--color-border: ...;`

### Tier 3: Component Tokens
- `--button-primary-bg: ...;`
- `--card-padding: ...;`
- `--input-radius: ...;`

## 3. Harmonic Scales & Interaction
- **Typography Scale:** [e.g. 1.25 Major Third Scale]
- **Spacing Scale:** [4px, 8px, 16px, 24px, 32px, 48px]
- **Interactive States:** Default, Hover, Active, Focus-visible, Disabled ครบถ้วน

## 4. แหล่งที่ใช้กับ UI จริง

| ui-ux-pro-max | frontend-design | impeccable |
| --- | --- | --- |
| [งานและจุดเสี่ยง] | [สิ่งที่แก้บนหน้าจอ] | [ผลตรวจและหลักฐาน] |

```

---

## 3. โครงสร้าง `REVIEW_GATE.md` (ใช้ในขั้นที่ 6.5)

เลือกหัวข้อตรวจรับตามขอบเขตงานและใช้สถานะเดียวกับรายงาน UX/UI

```markdown
# รายงานการตรวจรับคุณภาพระบบก่อนส่งมอบ (Multi-Role Review Gate)

## 1. ผลการตรวจแยกตาม 6 บทบาท
| บทบาท | สิ่งที่ตรวจ | สถานะ | หลักฐานหรือเหตุผล |
| --- | --- | --- | --- |
| System Architect | การแยก Domain และ Adapter และการทดสอบออฟไลน์ที่เกี่ยวข้อง | ยังไม่ได้ตรวจ | — |
| Lead Developer | โค้ดที่เปลี่ยนและความสอดคล้องกับสเปก | ยังไม่ได้ตรวจ | — |
| QA & Reliability Engineer | ผลชุดทดสอบและกรณีขอบที่เกี่ยวข้อง | ยังไม่ได้ตรวจ | — |
| Security Auditor | ขอบเขตและผลสแกนจาก `scripts/security_audit.py` | ยังไม่ได้ตรวจ | — |
| UX/UI & Usability Auditor | งานหลัก การเข้าถึง และทิศทางของหน้าที่เปลี่ยน | ยังไม่ได้ตรวจ | — |
| Orchestrator | คำตัดสินและรุ่นที่ตรวจรับ | ยังไม่ได้ตรวจ | — |

## 2. ตารางตรวจสอบ Visual Direction & Design System Scorecard
| หัวข้อตรวจสอบ | เกณฑ์ | สถานะ | หลักฐานหรือเหตุผล |
| --- | --- | --- | --- |
| ทิศทางภาพ | หน้าจอสอดคล้องกับทิศทางที่ตกลง | ยังไม่ได้ตรวจ | — |
| โครงหน้าและเส้นทาง | ผู้ใช้ทำงานหลักได้บนต้นแบบที่ตรวจ | ยังไม่ได้ตรวจ | — |
| Design tokens | ใช้ token ตามระบบและขอบเขตของงาน | ยังไม่ได้ตรวจ | — |
| เนื้อหา | ข้อมูลจำลองมีป้ายกำกับ และคำบนปุ่มบอกผลของการกด | ยังไม่ได้ตรวจ | — |
| ไอคอน | ไอคอนที่เป็นปุ่มมีชื่อที่เข้าถึงได้ และไอคอนตกแต่งไม่รบกวนการอ่าน | ยังไม่ได้ตรวจ | — |
| การโต้ตอบ | มีสถานะและกรอบโฟกัสที่มองเห็นได้ตามคอนโทรลที่ตรวจ | ยังไม่ได้ตรวจ | — |
| Contrast | วัดตัวอักษรและคอนโทรลตามเกณฑ์ที่โครงการใช้ | ยังไม่ได้ตรวจ | — |
| ขนาดจอและเป้าสัมผัส | ลองหน้าที่ขนาดจอและอุปกรณ์ที่ได้รับผล | ยังไม่ได้ตรวจ | — |
| สเกลภาพ | ระยะห่าง มุม และตัวอักษรสอดคล้องกับโปรเจกต์ | ยังไม่ได้ตรวจ | — |
| การทดสอบออฟไลน์ | รันกรณีที่เกี่ยวข้องกับการส่งมอบในสภาพแวดล้อมที่กำหนด | ยังไม่ได้ตรวจ | — |
| ประวัติตรวจรับ | อ้างรุ่นและหลักฐานใน `.pipeline/` | ยังไม่ได้ตรวจ | — |
```
