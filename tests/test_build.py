import os
import unittest
from pathlib import Path

import build


class TestImages(unittest.TestCase):
    def test_tree(self):
        for name in build.VERSIONS:
            self.assertEqual(build.chain(name)[0], "stock")
            if name != "stock":
                build.changes(name)
        self.assertEqual(build.changes("E04C"),
                         [(0x6F873, 0xC0), (0x6F875, 0x27), (0x6F877, 9)])

    def test_reject(self):
        for source in (b"", bytes(build.SIZE), bytes(build.SIZE + 1)):
            with self.assertRaises(ValueError):
                build.rebuild(source, "E04C")

    @unittest.skipUnless(os.getenv("JXG_STOCK"), "set JXG_STOCK for real images")
    def test_stock(self):
        stock = Path(os.environ["JXG_STOCK"]).read_bytes()
        images = {v: build.rebuild(stock, v) for v in build.VERSIONS}
        for v in ("E03B", "E03C", "E04B", "E04C"):
            for pos in range(0x270D, 0x2D0D, 128):
                self.assertEqual(sum(images[v][pos:pos+128]) % 256, 0)
        self.assertEqual(build.rebuild(images["E03B"], "E04C"), images["E04C"])
        with self.assertRaises(ValueError):
            build.rebuild(images["E03C"], "E04C")
        self.assertEqual(images["E04B"][0x6F873:0x6F878:2], bytes.fromhex("E0 7B 08"))

        for version, limit in (("E04B", 556000), ("E04C", 600000)):
            for value in (0, 506999, 507000, 556000, 556001, 594000, 600000, 600001, 0xffffffff):
                carry = simulate(images[version], value)
                self.assertEqual(carry, int(not 507000 <= value <= limit))
                self.assertEqual(branch(images[version], carry), 0x14 + carry)


# Narrow 8051 trace for the bounds check only. The call at 0x7CF6 is skipped.
def simulate(buf, val):
    pc = 0x6f872
    stack = []
    r = [0] * 8
    mem = val.to_bytes(4, 'big')

    def get():
        nonlocal pc
        v = buf[pc]
        pc += 1
        return v
    for _ in range(150):
        op = get()
        if 120 <= op <= 127:
            r[op - 120] = get()
        elif op == 144:
            q = get() * 256 + get()
        elif op == 18:
            t = get() * 256 + get()
            stack.append(pc)
            pc = t if t == 0x18cd else 0x60000 + t
        elif op == 34:
            if not stack:
                return c
            pc = stack.pop()
        elif op == 224:
            a = mem[q - 0xeea2]
        elif op == 163:
            q += 1
        elif 248 <= op <= 255:
            r[op - 248] = a
        elif 232 <= op <= 239:
            a = r[op - 232]
        elif op in (195, 211):
            c = int(op == 211)
        elif 152 <= op <= 159:
            t = a - r[op - 152] - c
            c = int(t < 0)
            a = t % 256
        elif op in (245, 66, 69):
            assert get() == 240
            if op == 245:
                b = a
            elif op == 66:
                b |= a
            else:
                a |= b
        elif op == 80:
            off = get()
            if not c:
                pc += off
        else:
            raise ValueError(hex(pc - 1))
    raise RuntimeError()

def branch(s, c):
    pc = 0x7cf2
    for _ in range(15):
        op = s[pc]
        if op in (80, 128):
            pc += 2 + (s[pc + 1] if op == 128 or not c else 0)
        elif op == 18:
            if pc == 0x7d1d:
                return event
            assert pc == 0x7cf6
            pc += 3
        elif op in (125, 126, 127):
            if op == 125:
                event = s[pc + 1]
            pc += 2
        else:
            raise ValueError(hex(pc))
