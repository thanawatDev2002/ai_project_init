# AI Engineer Project

Monorepo สำหรับงาน AI engineering แบบครบวงจร: frontend, backend, AI inference service และ pipeline สำหรับเทรนโมเดล

```
.
├── apps/
│   ├── web/          React + Vite + TypeScript (frontend)
│   └── api/          Spring Boot 3 + Java 21 (backend gateway)
├── services/
│   └── ai/           FastAPI inference service (serve scikit-learn model)
├── ml/               Training code: scikit-learn + PyTorch
│   ├── src/
│   ├── data/         raw/ processed/ (ไม่ commit ข้อมูลขนาดใหญ่)
│   ├── notebooks/    EDA / experiment
│   └── artifacts/    ผลลัพธ์จากการเทรน (gitignored)
├── docs/             Architecture notes
├── .devcontainer/    GitHub Codespaces / VS Code Dev Container
└── .github/workflows CI (build + test ทั้ง 3 ส่วน)
```

## Architecture

```
Browser ──> apps/web (Vite :5173)
                │  /api proxy
                ▼
           apps/api (Spring Boot :8080)
                │  REST
                ▼
           services/ai (FastAPI :8000) ──> models/*.joblib
                                              ▲
                                  ml/src (train) ┘
```

## เริ่มใช้งานใน GitHub Codespaces

1. กด **Code → Codespaces → Create codespace on main**
2. รอ `post-create.sh` ติดตั้ง dependency ให้ครบ (ครั้งแรกประมาณ 5-10 นาที)
3. เทรนโมเดลก่อน เพื่อให้ AI service มีไฟล์โมเดล:
   ```bash
   make train-sklearn      # สร้าง services/ai/models/sklearn_model.joblib
   make train-torch        # ตัวอย่าง PyTorch MLP -> ml/artifacts/torch_mlp.pt
   ```
4. เปิด 3 terminal:
   ```bash
   make dev-ai     # FastAPI  :8000  (docs ที่ /docs)
   make dev-api    # Spring   :8080
   make dev-web    # Vite     :5173
   ```

Codespaces จะ forward port 5173 / 8080 / 8000 ให้อัตโนมัติ

## คำสั่งที่ใช้บ่อย

| คำสั่ง | ความหมาย |
| --- | --- |
| `make setup` | ติดตั้ง dependency ทุกส่วน |
| `make train-sklearn` | เทรน Logistic Regression pipeline |
| `make train-torch` | เทรน PyTorch MLP |
| `make test` | รัน test ทั้ง AI / API / Web |
| `make up` / `make down` | รันทั้งระบบด้วย Docker Compose |

## แนวทางการพัฒนา

- **ML ทดลอง** ใน `ml/notebooks` แล้วย้ายโค้ดที่ใช้ซ้ำได้ไป `ml/src`
- **โมเดลที่ serve** วางใน `services/ai/models` และ version ด้วยชื่อไฟล์ เช่น `sklearn_model_v2.joblib`
- **Contract ระหว่างบริการ** คือ JSON ตาม `services/ai/app/schemas.py` และ `apps/api/.../dto`
- ไม่ commit secret: ใช้ `.env` (อยู่ใน `.gitignore`) และ `.env.example` เป็นตัวอย่าง

## Roadmap ที่แนะนำ

- [ ] เพิ่ม PostgreSQL + Flyway (apps/api) เก็บ log ของการทำนาย
- [ ] MLflow สำหรับ tracking experiment
- [ ] Export PyTorch เป็น ONNX แล้ว serve ผ่าน onnxruntime ใน services/ai
- [ ] Dockerfile สำหรับ apps/web (nginx) + deploy
