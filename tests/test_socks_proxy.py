"""SOCKS proxies need httpx's `socks` extra (socksio); building the client proves it ships."""

import unittest

import httpx

from goopdl.auth import _build_httpx_proxy


class SocksProxyTest(unittest.TestCase):
    def test_socks_schemes_build_a_client(self):
        for url in ("socks5://h:1080", "socks5h://h:1080", "socks5h://u:p@h:1080"):
            with self.subTest(url=url):
                with httpx.Client(proxy=_build_httpx_proxy(url)):
                    pass


if __name__ == "__main__":
    unittest.main()
