def latest(rows):
    out = {}
    for key, version, value in rows:
        if key not in out or version > out[key][0]:
            out[key] = (version, value)
    return {k: v for k, (_, v) in out.items()}


if __name__ == "__main__":
    assert latest([("a",2,4),("a",1,3)]) == {"a":4}
    assert latest([]) == {}
    assert latest([("a",1,2),("b",1,3)]) == {"a":2,"b":3}
    print("All examples passed")
