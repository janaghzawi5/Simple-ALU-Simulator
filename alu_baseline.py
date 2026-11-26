"""Baseline ALU model: classical gate-level style (1-bit full adders chained together).
Bits are stored in lists, least significant bit first."""

WIDTH = 8
NAMES = ["ADD", "SUB", "AND", "OR", "XOR", "NOT", "SHL", "SHR"]


def to_bits(x):
    return [(x >> i) & 1 for i in range(WIDTH)]


def to_number(bits):
    return sum(bit << i for i, bit in enumerate(bits))


def full_adder(a, b, cin):
    s = a ^ b ^ cin
    cout = (a & b) | (cin & (a ^ b))
    return s, cout


def ripple_add(A, B, cin):
    out, carry, carry_into_msb = [], cin, 0
    for i in range(WIDTH):
        if i == WIDTH - 1:
            carry_into_msb = carry
        s, carry = full_adder(A[i], B[i], carry)
        out.append(s)
    return out, carry, carry_into_msb


def alu_gate(op, a, b=0):
    if isinstance(op, int):
        op = NAMES[op]
    op = op.upper()
    A, B = to_bits(a & 0xFF), to_bits(b & 0xFF)
    c = v = 0
    if op == "ADD":
        R, c, cin = ripple_add(A, B, 0)
        v = c ^ cin
    elif op == "SUB":
        R, c, cin = ripple_add(A, [1 - x for x in B], 1)
        v = c ^ cin
    elif op == "AND":
        R = [x & y for x, y in zip(A, B)]
    elif op == "OR":
        R = [x | y for x, y in zip(A, B)]
    elif op == "XOR":
        R = [x ^ y for x, y in zip(A, B)]
    elif op == "NOT":
        R = [1 - x for x in A]
    elif op == "SHL":
        c, R = A[7], [0] + A[:7]
    elif op == "SHR":
        c, R = A[0], A[1:] + [0]
    else:
        raise ValueError("bad operation")
    flags = {"Z": int(not any(R)), "N": R[7], "C": c, "V": v}
    return to_number(R), flags