# Awesome ClickHouse

Choose the latest record per key when versions arrive out of order.

## Decision

Compare waiting for ReplacingMergeTree merges with querying argMax(value, version) grouped by key. Try delayed delivery of an older version and inspect raw rows before merging. FINAL applies merge logic during a read and may add work.

## Reading path

1. [Read replacement semantics](https://clickhouse.com/docs/engines/table-engines/mergetree-family/replacingmergetree)
2. [Check argMax behavior](https://clickhouse.com/docs/sql-reference/aggregate-functions/reference/argmax)
3. [Review FINAL](https://clickhouse.com/docs/sql-reference/statements/select/from)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def latest(rows):
    out = {}
    for key, version, value in rows:
        if key not in out or version > out[key][0]:
            out[key] = (version, value)
    return {k: v for k, (_, v) in out.items()}

assert latest([("a",2,4),("a",1,3)]) == {"a":4}
assert latest([]) == {}
assert latest([("a",1,2),("b",1,3)]) == {"a":2,"b":3}
```

## Limitations

Unique integer versions per key, non-null values and no deletion markers. Define a tie breaker when versions can collide. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
