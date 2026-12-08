# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-sol-1 /tmp/out-sol-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-sol-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-sol-2 python3 main.py
cmp /tmp/out-sol-1/entry.txt /tmp/out-sol-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text.

## Gate

```bash
python3 -c "t=open('/tmp/out-sol-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-sol-1/entry.txt
```

The entry is one line, 599 characters (599 bytes), inside the
required 1–600 character range, with no trailing newline.

## Read-back check

`main.py` re-reads the file it just wrote and asserts the bytes
match the entry string exactly, so a truncated or altered write
fails loudly instead of shipping a bad entry.
