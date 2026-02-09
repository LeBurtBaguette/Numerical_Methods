# demo_exercise_bin2dec.py

def convert_bin_to_float(_bin: str) -> float:    
    integer_part, fraction_part = _bin.split('.')

    frac = 0
    i = -1
    for c in fraction_part:
        frac += int(c) * 2**i
        i -= 1

    i = 0
    _int = 0
    for c in reversed(integer_part):
        _int += int(c) * 2**i
        i += 1

    return _int + frac


demo_str = '1.101101011'
print(convert_bin_to_float(demo_str))
print(1+0.5 + 1/8 + 1/16 + 1/64 + 1/256 + 1/512)