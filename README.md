# auth-log-analyzer
Python script that checks sample login records and flags repeated authentication failures

# Authentication Log Analyzer

A Python practice project that analyzes a sample login log for two users, Alice and Bob.

## How it works

Each record has four fields: `time / username / IP address / result`.

- Skips records with missing fields, empty fields, or a result other than `OK` or `FAIL`.
- Tracks consecutive failed logins separately for Alice and Bob.
- Prints a warning on the third failed login in a row.
- Reports a successful login after three or more failures, including the failure count and the IP address of the successful login.
- Resets each user's counter after a successful login and prints the totals at the end.

## Run

```bash
python3 auth_log_analyzer.py
```

The sample log is built into the script. No external packages are required.

## Example output

```text
WARN alice
Ошибка чтения
HIGH!!! alice: 4 ошибок. IP этого входа: 192.0.2.30
Количество обработанных записей: 10
Количество пропущенных записей: 1
```
