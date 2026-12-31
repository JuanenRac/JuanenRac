# =============================================================================
# JuanenRac profile - tests/test_quota_brake.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE.md
# =============================================================================
"""With the quota of GitHub spent, a whole run makes a few requests and keeps what it had read. No network: the transport is a double below the brake."""
from __future__ import annotations

import contextlib
import email.message
import io
import json
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
import urllib.response
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import dashboard_integrity
import dashboard_tests
import ecosystem_inventory
import ecosystem_progress
import gh_http
import sync_readme_versions

REPOS = [f"SAMPLE-{number:03d}" for number in range(190)]
API = "https://api.github.com/repos/o/r"
RAW = "https://raw.githubusercontent.com/o/r/main/a.json"


class Transport(urllib.request.BaseHandler):
    """Stands where the HTTPS connection would be and counts what reaches it."""

    handler_order = 400      # ahead of the real HTTPSHandler (500), so nothing of these tests reaches the network

    def __init__(self, code: int = 200, headers: "dict | None" = None, body: bytes = b"{}"):
        self.code, self.headers, self.body = code, headers or {}, body
        self.seen: list[str] = []
        self.lock = threading.Lock()

    def https_open(self, request):
        with self.lock:
            self.seen.append(request.full_url)
        headers = email.message.Message()
        for key, value in self.headers.items():
            headers[key] = value
        response = urllib.response.addinfourl(io.BytesIO(self.body), headers, request.full_url, self.code)
        response.msg = "x"
        return response


class Base(unittest.TestCase):
    def wire(self, transport: Transport, **config) -> gh_http.QuotaBrake:
        self.now = [1_000_000.0]
        self.slept: list[float] = []
        brake = gh_http.QuotaBrake(config, clock=lambda: self.now[0], sleep=self.slept.append)
        previous = gh_http.brake()
        self.addCleanup(gh_http.install_brake, previous)
        gh_http.install_brake(brake)
        offline = mock.patch("http.client.HTTPSConnection.connect", side_effect=AssertionError("a test reached the network"))
        offline.start()
        self.addCleanup(offline.stop)
        urllib.request.install_opener(urllib.request.build_opener(brake, transport))
        return brake

    def fetch(self, url: str) -> "tuple[int, bytes]":
        try:
            with urllib.request.urlopen(urllib.request.Request(url), timeout=5) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read()


class BrakeTests(Base):
    def test_a_refusal_holds_the_host_until_the_moment_github_names(self):
        transport = Transport(429, {"Retry-After": "3600"})
        self.wire(transport)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual([self.fetch(API)[0] for _ in range(20)], [429] * 20)
        self.assertEqual(len(transport.seen), 1)
        self.now[0] += 3601
        with contextlib.redirect_stderr(io.StringIO()):
            self.fetch(API)
        self.assertEqual(len(transport.seen), 2)

    def test_a_long_retry_after_never_reaches_a_caller_that_would_sleep_it(self):
        self.wire(Transport(403, {"Retry-After": "3600"}))
        with contextlib.redirect_stderr(io.StringIO()):
            for _ in range(2):
                try:
                    urllib.request.urlopen(API, timeout=5)
                except urllib.error.HTTPError as exc:
                    self.assertNotIn("Retry-After", exc.headers)

    def test_a_short_wait_is_left_to_the_caller(self):
        self.wire(Transport(429, {"Retry-After": "2"}))
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(urllib.error.HTTPError) as raised:
            urllib.request.urlopen(API, timeout=5)
        self.assertEqual(raised.exception.headers.get("Retry-After"), "2")

    def test_a_plain_forbidden_does_not_brake(self):
        transport = Transport(403, body=b'{"message":"Resource not accessible"}')
        self.wire(transport)
        self.assertEqual([self.fetch(API) for _ in range(3)], [(403, transport.body)] * 3)
        self.assertEqual(len(transport.seen), 3)

    def test_the_last_request_of_the_quota_holds_the_next_ones_of_that_bucket_only(self):
        transport = Transport(200, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1000600"})
        self.wire(transport)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.fetch(API)[0], 200)
            self.assertEqual(self.fetch(API)[0], 429)
            self.assertEqual(self.fetch("https://api.github.com/graphql")[0], 200)

    def test_a_raw_file_is_downloaded_once(self):
        transport = Transport(200, body=b'{"version":"1.0.0"}')
        self.wire(transport)
        self.assertEqual([self.fetch(RAW) for _ in range(4)], [(200, transport.body)] * 4)
        self.assertEqual(len(transport.seen), 1)

    def test_a_missing_raw_file_is_asked_once(self):
        transport = Transport(404)
        self.wire(transport)
        self.assertEqual([self.fetch(RAW)[0] for _ in range(3)], [404] * 3)
        self.assertEqual(len(transport.seen), 1)

    def test_the_pause_between_requests(self):
        self.wire(Transport(), request_pause_ms=250)
        self.fetch(API)
        self.fetch(API)
        self.assertEqual(self.slept, [0.25, 0.25])


class SpentQuotaRunTests(Base):
    """Every reader of a generation, one after the other, with all the answers refused: a few requests reach GitHub, not hundreds."""

    FEW = 16      # at most the ones already in flight in the threads of the first reader of each host

    def run_readers(self, transport: Transport) -> None:
        self.wire(transport)
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()), mock.patch("time.sleep"):
            tests = dashboard_tests.raw_fetch("o", sleep=lambda _s: None)
            manifests = dashboard_integrity.raw_fetcher("o")
            api = ecosystem_inventory.Api("token")
            for name in REPOS:
                tests(f"{name}/README.md")
                manifests(name, "main", "x.json")
                ecosystem_progress._fetch_raw(name, "x.json")
                with contextlib.suppress(RuntimeError):
                    api.get(f"/repos/o/{name}")
                store = gh_http.ConditionalGet()
                self.assertEqual(store.get(f"https://api.github.com/repos/o/{name}/releases", {}).how, "failed")

    def test_429_with_retry_after(self):
        transport = Transport(429, {"Retry-After": "3600"})
        self.run_readers(transport)
        self.assertLessEqual(len(transport.seen), self.FEW)

    def test_403_with_nothing_remaining(self):
        transport = Transport(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1003600"})
        self.run_readers(transport)
        self.assertLessEqual(len(transport.seen), self.FEW)


class SavedCopyTests(Base):
    def make(self, path: Path, clock) -> gh_http.ConditionalGet:
        return gh_http.ConditionalGet(path, clock=clock)

    def answer(self, code: int, etag: str = '"a"'):
        def opener(request, timeout):
            if code != 200:
                headers = email.message.Message()
                headers["X-RateLimit-Remaining"] = "0"
                raise urllib.error.HTTPError(request.full_url, code, "x", headers, io.BytesIO(b""))
            response = io.BytesIO(b'{"a":1}')
            response.headers = {"ETag": etag}
            return response
        return opener

    def test_a_304_renews_the_age_of_the_copy(self):
        now = [1_000_000.0]
        with tempfile.TemporaryDirectory() as folder:
            store = self.make(Path(folder) / "c.json", lambda: now[0])
            store.get(API, {}, opener=self.answer(200))
            now[0] += 73 * 3600
            self.assertEqual(store.get(API, {}, opener=self.answer(304)).how, "not_modified")
            now[0] += 60
            self.assertEqual(store.get(API, {}, opener=self.answer(403)).how, "stale")

    def test_the_copy_is_on_disk_before_the_run_ends(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "c.json"
            store = self.make(path, time.time)
            for number in range(gh_http.SAVE_EVERY):
                store.get(f"{API}/{number}", {}, opener=self.answer(200))
            self.assertEqual(len(json.loads(path.read_text(encoding="utf-8"))["entries"]), gh_http.SAVE_EVERY)

    def test_the_shared_copy_is_written_when_the_run_is_cut_short(self):
        with mock.patch.object(gh_http, "_shared", None), mock.patch.object(gh_http.atexit, "register") as register, \
                mock.patch.object(gh_http, "load_config", return_value=(dict(gh_http.DEFAULT_CONFIG), [])):
            store = gh_http.shared()
            register.assert_called_once_with(gh_http._save_shared, store)
            with mock.patch.object(store, "save") as save:
                gh_http._save_shared(store)
            save.assert_called_once_with()


class VersionIndexTests(Base):
    def test_check_with_every_read_refused_asks_once_per_repository_and_says_unchecked(self):
        transport = Transport(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1003600"})
        self.wire(transport)
        with mock.patch.dict(sync_readme_versions._release_cache, clear=True), mock.patch.object(sync_readme_versions, "UNREAD_RELEASES", set()), \
                mock.patch.dict("os.environ", {"GITHUB_TOKEN": "token"}), mock.patch.object(sys, "argv", ["x", "--check"]), \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            code = sync_readme_versions.main()
        self.assertEqual(code, 2)
        self.assertIn("SYNC_README_VERSIONS=UNCHECKED", out.getvalue())
        self.assertNotIn("CURRENT", out.getvalue())
        self.assertEqual(len(transport.seen), 1)


class NotCheckedTests(unittest.TestCase):
    def test_progress_and_status_checks_do_not_pass_without_data(self):
        import ecosystem_status
        unread = ecosystem_progress.FactsUnavailable("ERROR: nothing read", True)
        for module in (ecosystem_progress, ecosystem_status):
            with mock.patch.object(module, "compute", side_effect=unread), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(module.main(["--check"]), 2, module.__name__)
                self.assertEqual(module.main([]), 0, module.__name__)


class InventoryPauseTests(Base):
    def test_the_pause_is_applied(self):
        self.wire(Transport())
        with mock.patch.object(ecosystem_inventory.time, "sleep") as sleep:
            ecosystem_inventory.Api("token", pause_s=1).get("/repos/o/r")
        sleep.assert_called_once_with(1)


if __name__ == "__main__":
    unittest.main()
