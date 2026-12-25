#!/usr/bin/env python3

# Allow direct execution
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


import shutil

from test.helper import FakeYDL
from yt_dlp.cache import Cache


def _is_empty(d):
    return not any(Path(d).iterdir())


def _mkdir(d):
    Path(d).mkdir(exist_ok=True)


class TestCache(unittest.TestCase):
    def setUp(self):
        TEST_DIR = Path(__file__).resolve().parent
        TESTDATA_DIR = TEST_DIR / 'testdata'
        _mkdir(TESTDATA_DIR)
        self.test_dir = TESTDATA_DIR / 'cache_test'
        self.tearDown()

    def tearDown(self):
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)

    def test_cache(self):
        ydl = FakeYDL({
            'cachedir': self.test_dir,
        })
        c = Cache(ydl)
        obj = {'x': 1, 'y': ['ä', '\\a', True]}
        self.assertEqual(c.load('test_cache', 'k.'), None)
        c.store('test_cache', 'k.', obj)
        self.assertEqual(c.load('test_cache', 'k2'), None)
        self.assertFalse(_is_empty(self.test_dir))
        self.assertEqual(c.load('test_cache', 'k.'), obj)
        self.assertEqual(c.load('test_cache', 'y'), None)
        self.assertEqual(c.load('test_cache2', 'k.'), None)
        c.remove()
        self.assertFalse(self.test_dir.exists())
        self.assertEqual(c.load('test_cache', 'k.'), None)


if __name__ == '__main__':
    unittest.main()
