![Thai Language Pack · แพ็กภาษาไทยสำหรับ Hermes Agent](docs/images/thai-language-pack.png)

**[ดาวน์โหลด ZIP รุ่น 1.1.2](https://github.com/X13YZ0/hermes-thai-language-pack/releases/download/v1.1.2/hermes-thai-language-pack-1.1.2.zip)** · [บันทึกประจำรุ่น](https://github.com/X13YZ0/hermes-thai-language-pack/releases/latest) · [แจ้งคำแปลผิด](https://github.com/X13YZ0/hermes-thai-language-pack/issues/new) · [MIT](LICENSE)

ใช้เมนู ปุ่ม และข้อความระบบของ **Hermes Agent 1.1.2** เป็นภาษาไทยบน Desktop, CLI, Gateway และ TUI แพ็กนี้ไม่เปลี่ยนภาษาที่เอเจนต์ใช้ตอบแชต และไม่แปลผลลัพธ์จากเครื่องมือ

Community Thai translation for Hermes Agent. Maintained by [X13YZ0](https://github.com/X13YZ0), based on [shoesroom13/hermes-lang-thai](https://github.com/shoesroom13/hermes-lang-thai).

## ติดตั้งจาก GitHub

หากเปิดแพ็กภาษาไทยอื่นอยู่ ให้ปิดแพ็กนั้นก่อน เพราะทุกแพ็กใช้รหัสภาษา `th` ร่วมกัน จากนั้นเปิด Terminal หรือ PowerShell แล้วรันคำสั่งต่อไปนี้ทีละบรรทัด

```sh
hermes plugins install X13YZ0/hermes-thai-language-pack --ref 4cab289ea7e4aec18508410f55958cdc5d2350c5 --no-enable
hermes plugins enable hermes-thai-language-pack
hermes config set display.language th
```

หากเห็นคำเตือน `custom (unreviewed) source` หมายถึงกำลังติดตั้งจาก GitHub ของโครงการนี้โดยตรง รุ่นนี้ยังไม่ได้ผ่านการตรวจของ Hermes Market

ปิดแล้วเปิด Hermes ใหม่ ตรวจที่ **การตั้งค่า → รูปลักษณ์ → ภาษา** ควรเห็น **ภาษาไทย (Thai Language Pack)** หากใช้ Gateway หรือ TUI ให้เริ่มส่วนที่เปิดค้างไว้ใหม่ด้วย

<details>
<summary><strong>ติดตั้งจาก ZIP บน Windows</strong></summary>

1. ดาวน์โหลด [hermes-thai-language-pack-1.1.2.zip](https://github.com/X13YZ0/hermes-thai-language-pack/releases/download/v1.1.2/hermes-thai-language-pack-1.1.2.zip) จากหน้า Release ไม่ใช่ไฟล์ Source code
2. รัน `hermes config path` ใน PowerShell แล้วเปิดโฟลเดอร์ที่มี `config.yaml` ของโปรไฟล์ที่ต้องการ
3. สร้างโฟลเดอร์ `plugins\hermes-thai-language-pack` หากยังไม่มี แล้วแตก ZIP ลงในนั้นโดยตรง อย่าเขียนทับแพ็กเดิม ตรวจว่า `plugin.yaml` อยู่ข้างโฟลเดอร์ `locales` โดยไม่มีโฟลเดอร์ซ้อนอีกชั้น
4. รันคำสั่งด้านล่าง แล้วเปิด Hermes ใหม่

```powershell
hermes plugins info hermes-thai-language-pack
hermes plugins enable hermes-thai-language-pack
hermes config set display.language th
```

ไฟล์ ZIP มีเฉพาะข้อมูลภาษา เอกสาร และใบอนุญาต ไม่ต้องติดตั้ง Python เพิ่มเพื่อใช้แพ็ก

SHA-256 ของ ZIP ที่เผยแพร่ใน GitHub Release v1.1.2: `5546b3688b17bbeffe4845b898e83230ba95c72a1e9d7a707fec7b819393d9f3`

</details>

<details>
<summary><strong>ยังเห็นภาษาอังกฤษ หรืออยากเปลี่ยนกลับ</strong></summary>

ตรวจด้วย `hermes config get display.language` ว่าได้ `th` และใช้ `hermes plugins info hermes-thai-language-pack` เพื่อตรวจว่าเปิดใช้งานแล้ว หากยังเห็นภาษาอังกฤษเฉพาะบางจุด อาจเป็นข้อความที่แพ็กยังไม่รองรับ

หากต้องการกลับไปใช้ภาษาอังกฤษ ให้เปลี่ยนภาษาก่อนปิดแพ็ก แล้วเปิด Hermes ใหม่

```sh
hermes config set display.language en
hermes plugins disable hermes-thai-language-pack
```

</details>

## แปลไปแล้วเท่าไร

เทียบกับรายการข้อความของ [Hermes Agent 1.1.2](https://github.com/NousResearch/hermes-agent/tree/v1.1.2) โดยนับเฉพาะคีย์ที่ตรงกับต้นฉบับภาษาอังกฤษ

| ส่วนที่ใช้งาน | คีย์ในแพ็ก | คีย์อ้างอิง | คีย์ที่ขาด |
| :--- | ---: | ---: | ---: |
| Desktop รวมหน้าตาใหม่ | 8,012 | 8,032 | 20 |
| CLI, Gateway และแพลตฟอร์ม | 3,704 | 3,704 | 0 |
| TUI | 1,482 | 1,482 | 0 |
| **รวม** | **13,198** | **13,218** | **20** |

**99.85% คือสัดส่วนคีย์ที่พบ** ไม่ใช่คะแนนคุณภาพหรือสัดส่วนหน้าจอที่แปลครบ แพ็กนี้เพิ่มคีย์ที่ตรงกับรุ่นอ้างอิง 3,747 รายการจากต้นฉบับ ส่วน 20 คีย์บน Desktop เช่น คำแนะนำในช่องพิมพ์และปุ่มแสดงหรือซ่อนแถบด้านข้าง ต้องเปลี่ยนตามเงื่อนไขหรือแสดงหลายค่า จึงคงข้อความเดิมไว้

[รายงานก่อนปรับ](reports/baseline.json) · [ผลตรวจและรายการคีย์ที่ขาด](reports/coverage.json) · [แนวทางคำแปล](GLOSSARY.md)

## ช่วยปรับภาษาไทย

[เปิด Issue](https://github.com/X13YZ0/hermes-thai-language-pack/issues/new) แล้วระบุรุ่น Hermes ชื่อหน้าจอ ข้อความที่พบ และคำที่อยากใช้แทน เช่น **งานตามกำหนดเวลา → Cron ใหม่ → สร้างงานใหม่** หากแนบภาพ โปรดปิดบังข้อมูลส่วนตัวก่อน

<details>
<summary><strong>สำหรับผู้พัฒนา: ตรวจคำแปลและสร้าง ZIP</strong></summary>

ใช้ Python 3.10 ขึ้นไปกับ PyYAML 6 รัน `hermes --version` เพื่อดูตำแหน่งติดตั้ง แล้วระบุโฟลเดอร์ `locales` ของ Hermes ไม่ใช่ของปลั๊กอิน

```powershell
python -m pip install 'PyYAML>=6,<7'
python tools/check.py --reference "C:\path\to\hermes-agent\locales"
python tools/check.py --reference "C:\path\to\hermes-agent\locales" --json --strict
python -m unittest discover -s tests
hermes plugins validate . --json
python tools/package.py dist/hermes-thai-language-pack-1.1.2.zip
```

ตัวตรวจอ่าน `en.yaml`, `_keys.desktop.json` และ `_keys.tui.json` ในเครื่อง ตรวจคีย์ที่ขาดหรือเลิกใช้ คีย์ซ้ำ ชนิดข้อมูล และตัวแปรของ Core รวมถึง `{name}` ในข้อความ Desktop 4 รายการที่ระบุใน `DESKTOP_NAMED` ไฟล์อ้างอิง Desktop และ TUI มีเฉพาะชื่อคีย์ จึงต้องตรวจความหมายและลำดับอาร์กิวเมนต์กับข้อความภาษาอังกฤษแยกต่างหาก

รหัสจบ `0` หมายถึงผ่าน, `1` หมายถึงตัวแปรไม่ตรง หรือพบคีย์ขาดหรือเลิกใช้ในโหมด `--strict` และ `2` หมายถึงอ่านข้อมูลไม่ได้หรือรูปแบบไม่ถูกต้อง รุ่นนี้ `--strict` จะคืนค่า `1` เพราะมี 20 คีย์ที่ตั้งใจเว้นไว้ เครื่องมือสร้าง ZIP จะไม่เขียนทับไฟล์เดิม

</details>

## เครดิตและสัญญาอนุญาต

พัฒนาต่อยอดจาก [shoesroom13/hermes-lang-thai รุ่น 1.1.0](https://github.com/shoesroom13/hermes-lang-thai/tree/0c2f11bba4225fca17c7bf348c350bf55c3fdc18) โดย **shoesroom13** · Copyright (c) 2026 shoesroom13

โครงการนี้ดูแลแยกจากต้นฉบับ ไม่ใช่รุ่นทางการของผู้เขียนเดิมหรือ Nous Research หากแจกจ่ายต่อ โปรดแนบ [ใบอนุญาต MIT ฉบับเต็ม](LICENSE) และข้อความลิขสิทธิ์เดิมไว้ด้วย
