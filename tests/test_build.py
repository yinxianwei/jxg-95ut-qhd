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
    def test_reject(self):
        for source in (b"", bytes(build.SIZE), bytes(build.SIZE + 1)):
            with self.assertRaises(ValueError):
                build.rebuild(source, "E03B")

    @unittest.skipUnless(os.getenv("JXG_STOCK"), "set JXG_STOCK for real images")
    def test_stock(self):
        stock = Path(os.environ["JXG_STOCK"]).read_bytes()
        images = {v: build.rebuild(stock, v) for v in build.VERSIONS}

        data = images["E03B"]
        for pos in range(0x270D, 0x2D0D, 256):
            for block in (pos, pos + 128):
                self.assertEqual(sum(data[block:block+128]) % 256, 0)
            self.assertEqual(data[pos+54:pos+66], bytes.fromhex("6fc200a0a0a0555030203500"))
            self.assertEqual(data[pos+113:pos+124], b"JXG QHD 120")
