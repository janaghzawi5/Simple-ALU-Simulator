"""Simple 8-bit ALU Simulator (COA Project)."""

WIDTH = 8
MASK = (1 << WIDTH) - 1
SIGN = 1 << (WIDTH - 1)

OPS = {
    0b000: "ADD", 0b001: "SUB", 0b010: "AND", 0b011: "OR",
    0b100: "XOR", 0b101: "NOT", 0b110: "SHL", 0b111: "SHR",
}
NAMES = {v: k for k, v in OPS.items()}


def to_signed(v):
    v &= MASK
    return v - (1 << WIDTH) if v & SIGN else v


def alu(op, a, b=0):
    """Run one ALU operation. Returns (result, flags) with flags Z,N,C,V."""
    if isinstance(op, str):
        op = NAMES[op.upper()]
    a &= MASK
    b &= MASK
    c = v = 0
    if op == 0b000:                      # ADD
        t = a + b
        r = t & MASK
        c = 1 if t > MASK else 0
        v = 1 if (~(a ^ b) & (a ^ r)) & SIGN else 0
    elif op == 0b001:                    # SUB  (a + ~b + 1)
        t = a + ((~b) & MASK) + 1
        r = t & MASK
        c = 1 if t > MASK else 0         # C=1 means no borrow
        v = 1 if ((a ^ b) & (a ^ r)) & SIGN else 0
    elif op == 0b010:
        r = a & b
    elif op == 0b011:
        r = a | b
    elif op == 0b100:
        r = a ^ b
    elif op == 0b101:
        r = (~a) & MASK
    elif op == 0b110:                    # SHL by 1
        c = 1 if a & SIGN else 0
        r = (a << 1) & MASK
    elif op == 0b111:                    # SHR by 1 (logical)
        c = a & 1
        r = a >> 1
    else:
        raise ValueError("bad opcode")
    flags = {"Z": int(r == 0), "N": int(bool(r & SIGN)), "C": c, "V": v}
    return r, flags


def fmt(op, a, b):
    r, f = alu(op, a, b)
    name = op.upper() if isinstance(op, str) else OPS[op]
    return (f"{name:<3} A={a:08b} ({a:3d})  B={b:08b} ({b:3d})  ->  "
            f"R={r:08b} ({r:3d}, signed {to_signed(r):4d})  "
            f"Z={f['Z']} N={f['N']} C={f['C']} V={f['V']}")


def main():
    print("8-bit ALU Simulator  -  commands: OP A B   (e.g. ADD 100 50)   q = quit")
    print("Ops:", ", ".join(OPS.values()), "  | NOT/SHL/SHR use only A")
    while True:
        try:
            line = input("alu> ").strip()
        except EOFError:
            break
        if not line:
            continue
        if line.lower() in ("q", "quit", "exit"):
            break
        p = line.split()
        try:
            op = p[0].upper()
            if op not in NAMES:
                print("Unknown operation:", p[0]); continue
            a = int(p[1], 0)
            b = int(p[2], 0) if len(p) > 2 else 0
            print(fmt(op, a, b))
        except (IndexError, ValueError):
            print("Usage: OP A [B]   (decimal, 0x.. or 0b..)")


if __name__ == "__main__":
    main()