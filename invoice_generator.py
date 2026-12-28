#!/usr/bin/env python3
"""
Invoice Generator — sample project by Muhammad Ahtisham Irfan.

Reads items from a CSV file and generates a clean invoice as both
plain text (.txt) and HTML (.html), with subtotal, tax and grand total.
Python standard library only — no installs needed.

Usage:
    python3 invoice_generator.py sample_items.csv
    python3 invoice_generator.py sample_items.csv --tax 5 --client "Sample Client" --out invoice
"""
import argparse
import csv
import html
import sys
from datetime import date
from pathlib import Path


def load_items(csv_path):
    """Read items: columns item, quantity, unit_price. Returns list of dicts."""
    items = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"item", "quantity", "unit_price"}
        if not required.issubset({(h or "").strip() for h in reader.fieldnames or []}):
            raise ValueError(f"CSV must have columns: {', '.join(sorted(required))}")
        for row in reader:
            name = (row["item"] or "").strip()
            if not name:
                continue
            qty = float(row["quantity"])
            price = float(row["unit_price"])
            if qty <= 0 or price < 0:
                raise ValueError(f"Invalid quantity/price for item: {name}")
            items.append({"item": name, "quantity": qty, "unit_price": price,
                          "line_total": round(qty * price, 2)})
    if not items:
        raise ValueError("No items found in CSV.")
    return items


def totals(items, tax_percent):
    subtotal = round(sum(i["line_total"] for i in items), 2)
    tax = round(subtotal * tax_percent / 100, 2)
    return subtotal, tax, round(subtotal + tax, 2)


def money(n):
    return f"Rs {n:,.2f}"


def render_text(items, subtotal, tax, grand, tax_percent, client, inv_no):
    lines = [
        "=" * 56,
        "INVOICE (SAMPLE)",
        f"Invoice #: {inv_no}    Date: {date.today().isoformat()}",
        f"Billed to: {client}",
        "From: Muhammad Ahtisham Irfan — Front-End Developer & Virtual Assistant",
        "-" * 56,
        f"{'Item':<28}{'Qty':>6}{'Unit Price':>12}{'Total':>10}",
        "-" * 56,
    ]
    for i in items:
        qty = int(i["quantity"]) if i["quantity"].is_integer() else i["quantity"]
        lines.append(f"{i['item'][:28]:<28}{qty:>6}{i['unit_price']:>12,.2f}{i['line_total']:>10,.2f}")
    lines += [
        "-" * 56,
        f"{'Subtotal':<46}{subtotal:>10,.2f}",
        f"{f'Tax ({tax_percent:g}%)':<46}{tax:>10,.2f}",
        f"{'GRAND TOTAL':<46}{grand:>10,.2f}",
        "=" * 56,
        "Thank you for your business.",
        "Contact: ahtishamsoftwaredeveloper@gmail.com | WhatsApp: https://wa.me/923079783046",
    ]
    return "\n".join(lines) + "\n"


def render_html(items, subtotal, tax, grand, tax_percent, client, inv_no):
    rows = "\n".join(
        f"<tr><td>{html.escape(i['item'])}</td><td>{i['quantity']:g}</td>"
        f"<td>{money(i['unit_price'])}</td><td>{money(i['line_total'])}</td></tr>"
        for i in items)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Invoice {html.escape(inv_no)} (Sample)</title>
<style>
body{{font-family:system-ui,sans-serif;background:#f4f7fb;color:#0f172a;margin:0;padding:2rem 1rem}}
.box{{max-width:760px;margin:auto;background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:2rem}}
h1{{margin:0}} .muted{{color:#64748b}} table{{width:100%;border-collapse:collapse;margin:1.2rem 0}}
th,td{{text-align:left;padding:.6rem;border-bottom:1px solid #e2e8f0}}
td:nth-child(n+2),th:nth-child(n+2){{text-align:right}}
.total{{font-size:1.25rem;font-weight:800;text-align:right}}
.badge{{display:inline-block;background:#e0f2fe;color:#075985;padding:.2rem .7rem;border-radius:999px;font-size:.8rem;font-weight:700}}
</style></head><body><div class="box">
<span class="badge">SAMPLE INVOICE</span>
<h1>Invoice</h1>
<p class="muted">Invoice #: {html.escape(inv_no)} · Date: {date.today().isoformat()}<br>
Billed to: {html.escape(client)}<br>
From: Muhammad Ahtisham Irfan — Front-End Developer &amp; Virtual Assistant, Okara, Pakistan</p>
<table><thead><tr><th>Item</th><th>Qty</th><th>Unit Price</th><th>Total</th></tr></thead>
<tbody>{rows}</tbody></table>
<p style="text-align:right">Subtotal: {money(subtotal)}<br>Tax ({tax_percent:g}%): {money(tax)}</p>
<p class="total">Grand Total: {money(grand)}</p>
<p class="muted">Thank you for your business.<br>
ahtishamsoftwaredeveloper@gmail.com · https://wa.me/923079783046</p>
</div></body></html>
"""


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate a sample invoice from a CSV of items.")
    p.add_argument("csv", help="CSV file with columns: item, quantity, unit_price")
    p.add_argument("--tax", type=float, default=0, help="Tax percent (default 0)")
    p.add_argument("--client", default="Sample Client", help="Client name on invoice")
    p.add_argument("--invoice-no", default="INV-001", help="Invoice number")
    p.add_argument("--out", default="invoice", help="Output name prefix (default: invoice)")
    args = p.parse_args(argv)

    try:
        items = load_items(args.csv)
    except (OSError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    subtotal, tax, grand = totals(items, args.tax)
    txt = render_text(items, subtotal, tax, grand, args.tax, args.client, args.invoice_no)
    Path(f"{args.out}.txt").write_text(txt, encoding="utf-8")
    Path(f"{args.out}.html").write_text(
        render_html(items, subtotal, tax, grand, args.tax, args.client, args.invoice_no),
        encoding="utf-8")
    print(txt)
    print(f"Saved: {args.out}.txt and {args.out}.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
