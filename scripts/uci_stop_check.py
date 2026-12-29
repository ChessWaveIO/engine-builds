#!/usr/bin/env python3
"""Check that a packaged UCI engine starts and honours `stop`.

    uci_stop_check.py <engine-output-dir> <binary-name>

The app's analysis features start a long search and end it with `stop`, so an
engine that keeps thinking after `stop` (or never starts) must not be shipped.
The check: uci -> isready -> a long search -> `stop` must yield `bestmove`
within a few seconds. Engines that answer at once (book move, or a policy
network with no search such as Maia 2/3) pass: there is nothing to stop.
Exit status 0 = pass, 1 = fail.
"""
import os, queue, subprocess, sys, threading, time

STOP_LIMIT = 3.0  # seconds allowed between `stop` and `bestmove`


class Engine:
    def __init__(self, path, cwd):
        self.p = subprocess.Popen([path], cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, text=True, bufsize=1, errors="replace")
        self.q = queue.Queue()
        threading.Thread(target=self._pump, daemon=True).start()

    def _pump(self):
        for line in self.p.stdout:
            self.q.put(line.strip())
        self.q.put(None)

    def send(self, line):
        try:
            self.p.stdin.write(line + "\n")
            self.p.stdin.flush()
        except OSError:
            pass

    def wait_for(self, prefix, timeout):
        """Returns (found, lines). Stops early if the engine exits."""
        lines, end = [], time.monotonic() + timeout
        while True:
            left = end - time.monotonic()
            if left <= 0:
                return False, lines
            try:
                line = self.q.get(timeout=left)
            except queue.Empty:
                return False, lines
            if line is None:
                lines.append("<engine exited>")
                return False, lines
            lines.append(line)
            if line.startswith(prefix):
                return True, lines


def diagnose(out_dir, binary):
    """Context for a failure: what is actually on disk and how it is linked."""
    path = os.path.join(out_dir, binary)
    for cmd in (["id"], ["ls", "-la", out_dir], ["file", path], ["ldd", path]):
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            text = (res.stdout + res.stderr).strip()
        except Exception as exc:  # noqa: BLE001 - diagnostics only
            text = repr(exc)
        print(f"  $ {' '.join(cmd)}")
        for line in text.splitlines()[:25]:
            print(f"    {line[:200]}")


DIAG = None


def fail(msg, lines=()):
    print(f"FAIL: {msg}")
    for line in list(lines)[-8:]:
        print(f"    | {line[:160]}")
    if DIAG:
        diagnose(*DIAG)
    sys.exit(1)


def main():
    out_dir, binary = os.path.abspath(sys.argv[1]), sys.argv[2]
    path = os.path.join(out_dir, binary)
    global DIAG
    DIAG = (out_dir, binary)
    try:
        eng = Engine(path, out_dir)
    except OSError as exc:
        fail(f"cannot start {binary}: {exc}")
    eng.send("uci")
    ok, lines = eng.wait_for("uciok", 30)
    if not ok:
        fail(f"no uciok (exit status {eng.p.poll()})", lines)
    eng.send("isready")
    ok, lines = eng.wait_for("readyok", 120)
    if not ok:
        fail("no readyok", lines)
    eng.send("ucinewgame")

    verdict = None
    # Out-of-book position so a book move does not hide a missing `stop`.
    position = "position startpos moves a2a3 h7h6 h2h3 a7a6"
    for go in ("go movetime 30000", "go infinite"):
        eng.send(position)
        eng.send(go)
        early, lines = eng.wait_for("bestmove", 2.0)
        if lines and lines[-1] == "<engine exited>":
            fail(f"engine exited during '{go}'", lines)
        if early:
            verdict = f"answered '{go}' at once (nothing to stop)"
            continue
        t0 = time.monotonic()
        eng.send("stop")
        ok, lines = eng.wait_for("bestmove", STOP_LIMIT + 5)
        took = time.monotonic() - t0
        if not ok:
            eng.p.kill()
            fail(f"no bestmove within {STOP_LIMIT + 5:.0f}s of `stop` during '{go}'", lines)
        if took > STOP_LIMIT:
            eng.p.kill()
            fail(f"`stop` took {took:.1f}s during '{go}'")
        verdict = f"`stop` honoured in {took * 1000:.0f} ms during '{go}'"
        break

    eng.send("quit")
    try:
        eng.p.wait(timeout=10)
    except subprocess.TimeoutExpired:
        eng.p.kill()
        fail("engine did not exit on `quit`")
    print(f"PASS: {binary}: {verdict}")


if __name__ == "__main__":
    main()
