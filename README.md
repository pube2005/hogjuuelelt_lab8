# Lab08 — Continuous Integration (CI)

## 1. Зорилго

GitHub Actions ашиглан нэгж тест, кодын чанарын шалгалт,
аюулгүй байдлын шалгалт болон автомат мэдэгдлийг
CI workflow-д хэрэгжүүлэх.

## 2. Ашигласан технологи

- Python 3.11, 3.12, 3.13
- Pytest
- Pytest-cov
- GitHub Actions
- Black
- Flake8
- pip-audit
- Codecov
- Gmail SMTP
- Slack Incoming Webhooks

## 3. Хэрэгжүүлсэн ажил

- User болон Product классууд үүсгэсэн.
- Нийт 4 нэгж тест боловсруулсан.
- Python-ийн 3 хувилбарт автомат тест ажиллуулсан.
- Black болон Flake8 ашиглан кодын чанарыг шалгасан.
- Тест амжилтгүй болоход имэйл мэдэгдэл илгээдэг болгосон.
- pip-audit ашиглан dependency security scan хийсэн.
- Илэрсэн эмзэг байдлуудыг dependency шинэчлэлтээр зассан.
- Codecov ашиглан coverage тайлан байршуулсан.
- Slack-д CI үр дүнг автоматаар илгээдэг болгосон.
- Нууц мэдээллийг GitHub Secrets-д хадгалсан.

## 4. CI Workflow

Workflow файл: `.github/workflows/python-ci.yml`

Workflow нь push, pull request болон workflow_dispatch
үйлдлээр ажиллана.

Үндсэн jobs:

- test
- lint
- notify-on-failure
- security-scan
- slack-notification

## 5. Туршилтын үр дүн

| Шалгалт | Үр дүн |
|---|---|
| Unit tests | 4/4 Passed |
| Code coverage | 100% (13/13 lines) |
| Black | Passed |
| Flake8 | Passed |
| Security scan (өмнө) | 6 vulnerability reports |
| Security scan (дараа) | No known vulnerabilities found |
| Email notification | Success |
| Codecov | 100% |
| Slack notification | Success |
| GitHub Actions | Success |

## 6. Ажиллуулах заавар

```bash
pip install -r requirements.txt
python -m pytest
python -m black --check app tests
python -m flake8 app tests
```

## 7. Нотолгоо

Туршилтын үр дүнг `results/` хавтаст хадгалсан.

- pytest-pass.txt
- pytest-failure.txt
- pytest-restored.txt
- black-check.txt
- flake8-check.txt
- security-scan-before.txt
- security-scan-after.txt

## 8. Холбоос

- GitHub: https://github.com/pube2005/hogjuuelelt_lab8
- Actions: https://github.com/pube2005/hogjuuelelt_lab8/actions
- Codecov: https://app.codecov.io/github/pube2005/hogjuuelelt_lab8

## 9. Дүгнэлт

GitHub Actions ашиглан CI workflow амжилттай хэрэгжүүлсэн.
Нэгж тест, кодын чанар, аюулгүй байдлын шалгалт,
coverage тайлан болон автомат мэдэгдлүүдийг
бодитоор ажиллуулж баталгаажуулсан.
