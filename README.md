# 🧾 Python Invoice Generator

A small **sample CLI tool** that turns a CSV of items into a clean invoice — as both plain text and styled HTML — with subtotal, tax and grand total.

> **Sample / demo project** by Muhammad Ahtisham Irfan. Sample data only; no real client information.

## ✨ Features

- Reads items from CSV (`item, quantity, unit_price`)
- Calculates line totals, subtotal, tax (%) and grand total
- Outputs **two files**: `invoice.txt` and `invoice.html` (print-friendly)
- Input validation with clear error messages
- **Python standard library only** — nothing to install

## 🧰 Tech

Python 3 (argparse, csv, html, pathlib)

## ▶️ Usage

```bash
# Basic — uses the included sample data
python3 invoice_generator.py sample_items.csv

# With 5% tax and a client name
python3 invoice_generator.py sample_items.csv --tax 5 --client "Sample Client" --invoice-no INV-002 --out my_invoice
```

Options: `--tax` (percent), `--client`, `--invoice-no`, `--out` (output name prefix).

### Sample CSV format

```csv
item,quantity,unit_price
Landing page design (sample),1,15000
Virtual assistance hours (sample),10,800
```

## ✅ Tests

```bash
python3 -m unittest test_invoice_generator -v
```

11 tests cover CSV loading/validation, totals with and without tax, money
formatting, and text/HTML rendering (including HTML escaping).

## 👨‍💻 Work With Me

**Muhammad Ahtisham Irfan** — Front-End Developer & Virtual Assistant, Okara, Pakistan

- 💼 LinkedIn: https://www.linkedin.com/in/ahtisham-irfan/
- 🟢 Fiverr: https://www.fiverr.com/ahtisham_irfan
- 💬 WhatsApp: https://wa.me/923079783046
- 📧 Email: ahtishamsoftwaredeveloper@gmail.com
