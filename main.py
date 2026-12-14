import os

FULL = 0x3FE  # candidate bits for digits 1..9
ROW = tuple(i // 9 for i in range(81))
COL = tuple(i % 9 for i in range(81))
BOX = tuple((i // 27) * 3 + (i % 9) // 3 for i in range(81))
TO_VALUE = bytes((i - 48) if 48 <= i <= 57 else i for i in range(256))
TO_ASCII = bytes((i + 48) if i <= 9 else i for i in range(256))
DIGIT = {1 << d: d for d in range(1, 10)}

PEERS = []
for _i in range(81):
    _r, _c = divmod(_i, 9)
    _cells = {_r * 9 + k for k in range(9)}
    _cells.update(k * 9 + _c for k in range(9))
    _br, _bc = _r // 3 * 3, _c // 3 * 3
    _cells.update((_br + dr) * 9 + _bc + dc for dr in range(3) for dc in range(3))
    _cells.discard(_i)
    PEERS.append(tuple(_cells))
PEERS = tuple(PEERS)

UNITS = []
for _r in range(9):
    UNITS.append(tuple(_r * 9 + k for k in range(9)))
for _c in range(9):
    UNITS.append(tuple(k * 9 + _c for k in range(9)))
for _br in range(0, 9, 3):
    for _bc in range(0, 9, 3):
        UNITS.append(tuple((_br + dr) * 9 + _bc + dc
                           for dr in range(3) for dc in range(3)))
UNITS = tuple(UNITS)


def assign(grid, cand, stack):
    """Place every (cell, bit) on the stack, cascading naked singles."""
    peers = PEERS
    digit = DIGIT
    while stack:
        i, bit = stack.pop()
        if grid[i]:
            if grid[i] != digit[bit]:
                return False
            continue
        if cand[i] and not cand[i] & bit:
            return False
        grid[i] = digit[bit]
        cand[i] = 0
        for p in peers[i]:
            cp = cand[p]
            if cp & bit:
                cp ^= bit
                if not cp:
                    return False
                cand[p] = cp
                if not cp & (cp - 1):
                    stack.append((p, cp))
    return True


def search(grid, cand):
    # Hidden singles: a digit with only one possible cell in a unit.
    # For each unit, bits seen once and never twice are exactly those.
    while True:
        stack = []
        for unit in UNITS:
            once = 0
            twice = 0
            for i in unit:
                cp = cand[i]
                twice |= once & cp
                once |= cp
            hidden = once & ~twice
            while hidden:
                bit = hidden & -hidden
                hidden ^= bit
                for i in unit:
                    if cand[i] & bit:
                        if cand[i] != bit:
                            stack.append((i, bit))
                        break
        if not stack:
            break
        if not assign(grid, cand, stack):
            return None

    # Branch on the blank with the fewest candidates (MRV).
    best = -1
    best_cand = 0
    best_count = 10
    for i, cp in enumerate(cand):
        if cp:
            count = cp.bit_count()
            if count < best_count:
                best_count = count
                best = i
                best_cand = cp
                if count == 2:
                    break
    if best < 0:
        return grid
    while best_cand:
        bit = best_cand & -best_cand
        best_cand ^= bit
        grid2 = bytearray(grid)
        cand2 = cand[:]
        if assign(grid2, cand2, [(best, bit)]):
            result = search(grid2, cand2)
            if result is not None:
                return result
    return None


def solve(grid):
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9
    for i, v in enumerate(grid):
        if v:
            bit = 1 << v
            rows[ROW[i]] |= bit
            cols[COL[i]] |= bit
            boxes[BOX[i]] |= bit
    cand = [0] * 81
    stack = []
    for i, v in enumerate(grid):
        if not v:
            cp = FULL & ~(rows[ROW[i]] | cols[COL[i]] | boxes[BOX[i]])
            cand[i] = cp
            if cp and not cp & (cp - 1):
                stack.append((i, cp))
    if stack and not assign(grid, cand, stack):
        return None
    return search(grid, cand)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        raw = f.read()
    nl = raw.index(b"\n")
    total = int(raw[:nl])
    digits = raw[nl + 1:].replace(b"\n", b"").translate(TO_VALUE)
    lines = []
    for p in range(total):
        solved = solve(bytearray(digits[p * 81:(p + 1) * 81]))
        text = bytes(solved).translate(TO_ASCII)
        lines.extend(text[r * 9:r * 9 + 9] for r in range(9))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "wb") as f:
        f.write(b"\n".join(lines) + b"\n")


if __name__ == "__main__":
    main()
