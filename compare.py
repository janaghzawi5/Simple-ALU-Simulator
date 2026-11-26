"""Compare the baseline and the advanced model on the test table and on ALL possible inputs."""
import inspect
import alu as adv, alu_baseline as base
from test_alu import TESTS, run

OPS = base.NAMES

def exhaustive():
    diff = total = 0
    counts = {op: {"Z": 0, "N": 0, "C": 0, "V": 0} for op in OPS}
    for op in OPS:
        for a in range(256):
            for b in range(256):
                r1, f1 = base.alu_gate(op, a, b)
                r2, f2 = adv.alu(op, a, b)
                total += 1
                if r1 != r2 or f1 != f2:
                    diff += 1
                for k in "ZNCV":
                    counts[op][k] += f2[k]
    return total, diff, counts

def code_lines(*objs):
    n = 0
    for o in objs:
        for line in inspect.getsource(o).splitlines():
            s = line.strip()
            if s and not s.startswith("#") and not s.startswith('"""'):
                n += 1
    return n

def loc():
    return (code_lines(base.to_bits, base.to_number, base.full_adder, base.ripple_add, base.alu_gate),
            code_lines(adv.alu))

if __name__ == "__main__":
    pb, pa = run(verbose=False)
    total, diff, _ = exhaustive()
    lb, la = loc()
    print("python compare.py")
    print(f"Test table : baseline {pb}/{len(TESTS)} passed, advanced {pa}/{len(TESTS)} passed")
    print(f"All inputs : {total} cases compared (8 operations x 256 x 256)")
    print(f"Differences: {diff} (result and flags)")
    print(f"Code lines : baseline {lb}, advanced {la}")