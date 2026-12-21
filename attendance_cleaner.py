#!/usr/bin/env python3
"""Clean class attendance CSVs: trim names, normalize Pakistani WhatsApp numbers, remove duplicates."""
import csv, re, sys
def normalize_phone(value):
    digits = re.sub(r"\D", "", value or "")
    if digits.startswith("92") and len(digits) == 12:
        return "0" + digits[2:]
    if len(digits) == 10 and digits.startswith("3"):
        return "0" + digits
    return digits
def clean_rows(rows):
    seen, out = set(), []
    for row in rows:
        name = " ".join((row.get("name") or "").split()).title()
        phone = normalize_phone(row.get("whatsapp") or row.get("phone") or "")
        email = (row.get("email") or "").strip().lower()
        key = email or phone or name.lower()
        if not name or key in seen: continue
        seen.add(key); out.append({"name": name, "email": email, "whatsapp": phone})
    return sorted(out, key=lambda r: r["name"].lower())
def main(inp, outp):
    with open(inp, newline="", encoding="utf-8-sig") as f: rows = clean_rows(csv.DictReader(f))
    with open(outp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["name","email","whatsapp"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} clean rows to {outp}")
if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit("Usage: attendance_cleaner.py input.csv output.csv")
    main(sys.argv[1], sys.argv[2])
