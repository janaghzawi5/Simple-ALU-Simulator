"""Test table. Runs the same test cases on both models: baseline (alu_baseline.py) and advanced (alu.py)."""
from alu import alu
from alu_baseline import alu_gate

# id, op, A, B, expected R, Z, N, C, V, purpose
TESTS = [
 ("T01","ADD",  25,  17,  42,0,0,0,0,"Normal addition"),
 ("T02","ADD", 200,  100, 44,0,0,1,0,"Unsigned carry out"),
 ("T03","ADD", 100,  50, 150,0,1,0,1,"Signed overflow (+ + = -)"),
 ("T04","ADD", 255,   1,   0,1,0,1,0,"Wrap to zero (Z and C)"),
 ("T05","SUB",  50,  20,  30,0,0,1,0,"Normal subtraction"),
 ("T06","SUB",  20,  50, 226,0,1,0,0,"Negative result (borrow)"),
 ("T07","SUB",  77,  77,   0,1,0,1,0,"Equal operands give zero"),
 ("T08","SUB", 128,   1, 127,0,0,1,1,"Signed overflow (-128 - 1)"),
 ("T09","AND", 0b11001100, 0b10101010, 0b10001000,0,1,0,0,"Bitwise AND"),
 ("T10","OR",  0b11001100, 0b10101010, 0b11101110,0,1,0,0,"Bitwise OR"),
 ("T11","XOR", 0b11001100, 0b10101010, 0b01100110,0,0,0,0,"Bitwise XOR"),
 ("T12","XOR",  0xFF, 0xFF,   0,1,0,0,0,"XOR of equal values gives zero"),
 ("T13","NOT", 0b00001111,   0, 0b11110000,0,1,0,0,"Bitwise NOT"),
 ("T14","SHL", 0b01000001,   0, 0b10000010,0,1,0,0,"Shift left, no carry"),
 ("T15","SHL", 0b10000001,   0, 0b00000010,0,0,1,0,"Shift left, carry out"),
 ("T16","SHR", 0b00000101,   0, 0b00000010,0,0,1,0,"Shift right, carry is the lowest bit"),
 ("T17","SHR", 0b00000001,   0,           0,1,0,1,0,"Shift right to zero"),
 ("T18","ADD",  300,  10,  54,0,0,0,0,"Input wider than 8 bits is cut (300 becomes 44)"),
]

def check(fn, t):
    tid, op, a, b, er, z, n, c, v, _ = t
    r, f = fn(op, a, b)
    got = "%d%d%d%d" % (f["Z"], f["N"], f["C"], f["V"])
    exp = "%d%d%d%d" % (z, n, c, v)
    return r, got, exp, (r == er and got == exp)

def run(verbose=True):
    pb = pa = 0
    if verbose:
        print("ID   Op     A    B | Expected R ZNCV | Baseline R ZNCV | Advanced R ZNCV | Result")
        print("-" * 86)
    for t in TESTS:
        rb, gb, exp, okb = check(alu_gate, t)
        ra, ga, _, oka = check(alu, t)
        pb += okb; pa += oka
        if verbose:
            print(f"{t[0]:<4} {t[1]:<3} {t[2] & 255:>4} {t[3] & 255:>4} |   {t[4]:>3}   {exp}   |   {rb:>3}  {gb}    |   {ra:>3}  {ga}    | "
                  f"{'PASS' if (okb and oka) else 'FAIL'}")
    if verbose:
        print("-" * 86)
        print(f"Baseline: {pb}/{len(TESTS)} tests passed    Advanced: {pa}/{len(TESTS)} tests passed")
    return pb, pa

if __name__ == "__main__":
    pb, pa = run()
    raise SystemExit(0 if pb == pa == len(TESTS) else 1)