#!/usr/bin/env python3
"""Deterministic frame capture of motion/index.html -> mp4 (720x1280, 24fps).
Uses headless Chrome via raw CDP (websockets), parallel workers, resumable frames.
Usage:
  python3 scripts/render_motion.py --prepare          # copy html to local ext4 workdir
  python3 scripts/render_motion.py --workers 4        # capture all frames
  python3 scripts/render_motion.py --bench 12         # quick timing test
  python3 scripts/render_motion.py --encode           # frames -> mp4
"""
import argparse
import base64
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
import urllib.request

from websockets.sync.client import connect

REPO = pathlib.Path(__file__).resolve().parent.parent
WORK = pathlib.Path.home() / "motion-work"
HTML = WORK / "motion" / "index.html"
FRAMES = WORK / "frames"
FPS = 24
DUR = 112.47
NFRAMES = int(round(DUR * FPS))


def prepare():
    (WORK / "motion").mkdir(parents=True, exist_ok=True)
    FRAMES.mkdir(parents=True, exist_ok=True)
    shutil.copy2(REPO / "motion" / "index.html", HTML)


class CDP:
    def __init__(self, port):
        self.id = 0
        ws_url = None
        for _ in range(80):
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1) as r:
                    tabs = json.load(r)
                pages = [t for t in tabs if t.get("type") == "page"]
                if pages:
                    ws_url = pages[0]["webSocketDebuggerUrl"]
                    break
            except Exception:
                time.sleep(0.25)
        if not ws_url:
            raise RuntimeError("chrome devtools not ready")
        self.ws = connect(ws_url, max_size=None, open_timeout=20)
        self.send("Page.enable")
        self.send("Runtime.enable")

    def send(self, method, **params):
        self.id += 1
        mid = self.id
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})

    def eval(self, expr, awaitp=False):
        r = self.send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=awaitp)
        if "exceptionDetails" in r:
            raise RuntimeError(f"eval failed: {r['exceptionDetails']}")
        return r.get("result", {}).get("value")


def launch(port, lang):
    prof = pathlib.Path(f"/tmp/chrome-motion-{port}")
    if prof.exists():
        shutil.rmtree(prof, ignore_errors=True)
    url = HTML.as_uri() + f"?capture=1&lang={lang}&t=0"
    cmd = [
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars", "--no-first-run",
        "--no-default-browser-check", "--allow-file-access-from-files",
        "--force-device-scale-factor=1", "--window-size=720,1280",
        f"--remote-debugging-port={port}", f"--user-data-dir={prof}", url,
    ]
    log = open(f"/tmp/chrome-motion-{port}.log", "wb")
    return subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)


def wait_ready(cdp):
    for _ in range(240):
        try:
            if cdp.eval("window.__ready === true"):
                return
        except Exception:
            pass
        time.sleep(0.15)
    raise RuntimeError("motion page not ready")


def capture_range(worker, workers, lang, start_override=None, end_override=None, quality=90):
    base_port = 9300 + worker * 17
    proc = launch(base_port, lang)
    try:
        cdp = None
        for attempt in range(6):
            try:
                cdp = CDP(base_port)
                break
            except Exception as e:
                time.sleep(0.7)
                if attempt == 5:
                    raise
        cdp.send("Emulation.setDeviceMetricsOverride", width=720, height=1280, deviceScaleFactor=1, mobile=False)
        cdp.send("Page.navigate", url=HTML.as_uri() + f"?capture=1&lang={lang}&t=0")
        time.sleep(0.35)
        wait_ready(cdp)
        cdp.eval("window.setTime(0)")
        # frame ranges
        if start_override is not None:
            s, e = start_override, end_override
        else:
            per = (NFRAMES + workers - 1) // workers
            s = worker * per
            e = min(NFRAMES, s + per)
        t0 = time.time()
        done = 0
        for i in range(s, e):
            fp = FRAMES / f"f{i:05d}.jpg"
            if fp.exists() and fp.stat().st_size > 1000:
                continue
            t = i / FPS
            cdp.eval(f"window.setTime({t:.5f})")
            r = cdp.send("Page.captureScreenshot", format="jpeg", quality=quality,
                         clip={"x": 0, "y": 0, "width": 720, "height": 1280, "scale": 1},
                         fromSurface=True, optimizeForSpeed=True)
            fp.write_bytes(base64.b64decode(r["data"]))
            done += 1
            if done % 100 == 0:
                el = time.time() - t0
                print(f"[w{worker}] {i-s+1}/{e-s} ({el:.0f}s, {el/max(1,done):.2f}s/f)", flush=True)
        print(f"[w{worker}] DONE {s}-{e-1} new={done} in {time.time()-t0:.0f}s", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()


def encode(workers=4):
    out = WORK / "future-human-motion.mp4"
    cmd = ["ffmpeg", "-y", "-framerate", str(FPS), "-start_number", "0",
           "-i", str(FRAMES / "f%05d.jpg"),
           "-frames:v", str(NFRAMES),
           "-c:v", "libx264", "-preset", "slow", "-crf", "19",
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart",
           "-vf", "format=yuv420p", str(out)]
    subprocess.run(cmd, check=True)
    print("wrote", out, out.stat().st_size)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--worker", type=int, default=-1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--lang", default="zh")
    ap.add_argument("--start", type=int, default=None)
    ap.add_argument("--end", type=int, default=None)
    ap.add_argument("--bench", type=int, default=0)
    ap.add_argument("--encode", action="store_true")
    a = ap.parse_args()
    if a.prepare:
        prepare()
    if not HTML.exists():
        prepare()
    if a.encode:
        encode()
        return
    if a.bench:
        capture_range(0, 1, a.lang, start_override=0, end_override=a.bench)
        return
    if a.worker >= 0:
        capture_range(a.worker, a.workers, a.lang, a.start, a.end)
        return
    from multiprocessing import Process
    ps = []
    for w in range(a.workers):
        p = Process(target=capture_range, args=(w, a.workers, a.lang))
        p.start()
        ps.append(p)
    for p in ps:
        p.join()


if __name__ == "__main__":
    main()
