# Attendance Cleaner

A small, dependency-free Python tool for teachers and class organizers. It cleans attendance CSV exports by trimming names, normalizing Pakistani WhatsApp numbers (`+92...` to `03...`), lowercasing emails, removing duplicates, and sorting students A-Z.

## Usage
```bash
python3 attendance_cleaner.py input.csv output.csv
```
Input columns: `name,email,whatsapp`

## Why
Built from real class attendance work at IT Hub Mardan, where form exports had duplicate rows, mixed phone formats, and inconsistent capitalization.

MIT License. Contributions welcome.
