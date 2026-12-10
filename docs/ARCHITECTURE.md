# Architecture

| Component | Tech | Responsibility |
| --- | --- | --- |
| apps/web | React 18, Vite, TypeScript | UI, เรียก API ผ่าน `/api` |
| apps/api | Spring Boot 3.4, Java 21 | Public API, validation, auth (ในอนาคต), เรียก AI service |
| services/ai | FastAPI, scikit-learn, joblib | Inference โมเดล, health, schema |
| ml | scikit-learn, PyTorch, pandas | เทรน, evaluate, export artifact |

## Principles
- บริการแยกกันด้วย HTTP + JSON contract ที่ชัดเจน
- ML code ไม่ปนกับ serving code: `ml/` เทรน, `services/ai/` serve
- Artifact ของโมเดลมี metrics คู่กันเสมอ (`*.metrics.json`)
- Config ผ่าน environment variable (12-factor)
