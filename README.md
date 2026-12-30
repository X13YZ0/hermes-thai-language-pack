# Thai Language Pack – แพ็กภาษาไทยสำหรับ Hermes

ชุดภาษา `hermes-thai-language-pack` รุ่น 1.2.3 สำหรับ Desktop รวมหน้าตาใหม่, CLI/Gateway และ TUI ใช้รหัสภาษา `th` อ้างอิง Hermes Agent 1.1.2 เฉพาะข้อความส่วนติดต่อผู้ใช้ ไม่เปลี่ยนภาษาในบทสนทนาและไม่แปลผลลัพธ์เครื่องมือ

## เครดิตและสัญญาอนุญาต

พัฒนาต่อยอดจาก [shoesroom13/hermes-lang-thai](https://github.com/shoesroom13/hermes-lang-thai/tree/0c2f11bba4225fca17c7bf348c350bf55c3fdc18) รุ่น 1.1.0 โดย **shoesroom13** — Copyright (c) 2026 shoesroom13. ขอบคุณสำหรับคำแปลต้นฉบับ ชุดนี้เป็นงานต่อยอดอิสระ ไม่ใช่รุ่นทางการของผู้เขียนเดิมหรือ Nous Research หากแจกจ่ายต่อให้เก็บไฟล์ [LICENSE](LICENSE) ฉบับเต็มไว้ด้วย (MIT)

สิ่งที่เพิ่ม: ปรับชุดข้อความตาม [Hermes v1.1.2](https://github.com/NousResearch/hermes-agent/tree/v1.1.2) รวมข้อความในหน้าตาใหม่ แก้ตัวแปรและศัพท์บางส่วน เพิ่มอภิธานศัพท์ ตัวตรวจการเปลี่ยนแปลงและเครื่องมือสร้าง ZIP

## ความครอบคลุมเทียบกับ Hermes Agent 1.1.2

| ส่วน | คีย์ที่พบในแพ็ก / คีย์อ้างอิง |
|---|---:|
| Desktop รวมหน้าตาใหม่ | 8,012 / 8,032 |
| CLI, Gateway และแพลตฟอร์ม | 3,704 / 3,704 |
| TUI | 1,482 / 1,482 |
| รวม | 13,198 / 13,218 (99.85%) |

เพิ่มคีย์ที่ตรงกับรุ่นนี้ 3,747 รายการจากต้นฉบับ คงภาษาอังกฤษไว้ 20 รายการบน Desktop เพราะต้องแสดงหลายค่าหรือเปลี่ยนข้อความตามเงื่อนไข เช่น คำแนะนำในช่องพิมพ์ และปุ่มแสดง/ซ่อนแถบด้านข้าง เปอร์เซ็นต์นี้นับตามคีย์ ไม่ใช่สัดส่วนข้อความที่มองเห็นบนหน้าจอ

## ใช้งานบน Windows

1. เลือกใช้แพ็กภาษาไทยเพียงชุดเดียว เพราะแพ็กเดิมและ Thai Language Pack ใช้ `th` เหมือนกัน หากมีของเดิม ให้ปิดใช้งานก่อนและอย่าเขียนทับโฟลเดอร์เดิม
2. ใน PowerShell ใช้ `hermes config path` เพื่อดูที่ตั้ง `config.yaml` ของโปรไฟล์ที่ต้องการ เปิดโฟลเดอร์ที่เก็บไฟล์นั้น แล้วสร้าง `plugins\hermes-thai-language-pack` ถ้ายังไม่มี แตก ZIP ลงในโฟลเดอร์นี้โดยตรง ตรวจว่าได้ `plugins\hermes-thai-language-pack\plugin.yaml` และ `locales` อยู่ข้างกัน
3. เรียก `hermes plugins info hermes-thai-language-pack` เพื่อตรวจสอบแพ็ก แล้ว `hermes plugins enable hermes-thai-language-pack` หากยังไม่เปิดใช้ ปิดแล้วเปิด Hermes ใหม่ เลือก **ภาษาไทย (Thai Language Pack)** ในตัวเลือกภาษา หรือเรียก `hermes config set display.language th` แล้วเริ่ม Gateway/TUI ที่เปิดอยู่ใหม่
4. หากต้องการย้อนกลับ ให้เลือกภาษาเดิมก่อน (เช่น `hermes config set display.language en`) แล้วใช้ `hermes plugins disable hermes-thai-language-pack` และเริ่มแอปใหม่

แพ็กนี้มีแต่ข้อมูล ไม่มีโค้ดที่รันเมื่อโหลด ไม่ต้องติดตั้ง Python เพิ่มเพื่อใช้งานแพ็ก

## ตรวจคำแปลหลังอัปเดต (สำหรับผู้พัฒนา)

จากโฟลเดอร์โครงการ ใช้ Python 3.10+ และ PyYAML 6 ในสภาพแวดล้อมพัฒนาของคุณ ดูตำแหน่ง Install directory ด้วย `hermes --version` แล้วใช้โฟลเดอร์ `locales` ในนั้นเป็นแหล่งอ้างอิง ไม่ใช่ `locales` ของปลั๊กอิน

```powershell
python -m pip install 'PyYAML>=6,<7'
python tools/check.py --reference "C:\path\to\hermes-agent\locales"
python tools/check.py --reference "C:\path\to\hermes-agent\locales" --json --strict
python -m unittest discover -s tests
hermes plugins validate . --json
python tools/package.py dist/hermes-thai-language-pack-1.2.3.zip
```

ตัวตรวจทำงานในเครื่องเมื่อเรียกใช้ ไม่ส่งข้อความออกไปภายนอก อ่าน `en.yaml`, `_keys.desktop.json` และ `_keys.tui.json` ตรวจคีย์ที่ขาด (`missing`) หรือเลิกใช้ (`obsolete`) ค่า YAML ซ้ำ/ผิดชนิด และตัวแปรของ Core รวมถึง `{name}` ในข้อความ Desktop 4 รายการที่กำหนดไว้ใน `DESKTOP_NAMED` (`format_errors`) คีย์ที่ขาดใช้ภาษาอังกฤษของ Hermes แทน ไม่ควรเติมข้อความเดาเพื่อให้ตัวเลขครบ โดยเฉพาะคีย์ที่ต้องอาศัยอาร์เรย์หรือเงื่อนไข

รหัสจบ 0 = ตรวจผ่าน, 1 = พบตัวแปรที่ตรวจสอบไม่ตรงกับต้นฉบับ หรือเมื่อใช้ `--strict` แล้วยังมีคีย์ขาดหรือเลิกใช้, 2 = อ่านข้อมูลไม่ได้หรือรูปแบบไม่ถูกต้อง ไฟล์ JSON ของ Desktop และ TUI มีเฉพาะชื่อคีย์ จึงต้องตรวจอาร์กิวเมนต์และความหมายจากต้นฉบับภาษาอังกฤษแยกต่างหาก จำนวนคีย์ตรงกันไม่ใช่ผลทดสอบการแสดงผลทุกหน้าจอ ดู `reports/baseline.json`, `reports/coverage.json` และ `GLOSSARY.md` ในคลังซอร์สโค้ด
