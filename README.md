# Python Practice

Structured Python exercises working from basic loops up to a functional auth log parser with brute-force detection.

Built as a companion to my published [linux-auth-log-parser](https://github.com/ibrahimatoum/linux-auth-log-parser). Every pattern in the final parser like filtering, split-and-extract, dictionary counting, threshold alerting, and file I/O was learned through the exercise batches in this repo.

## Structure

- `exercises.py` — exercise batches: loops, conditionals, lists, strings, dictionaries, functions
- `mini_parser/` — capstone: a from-scratch SSH auth log parser
- `auth_parser.py` — reads a log, counts failed logins per user and per source IP, writes alerts to a report
- `auth.log` — sample log (documentation IPs, fabricated usernames)
- `report.txt` — example output

## Usage

```
cd mini_parser
python3 auth_parser.py
```
