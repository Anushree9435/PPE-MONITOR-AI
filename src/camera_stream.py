"""
Ultra-Low Latency Threaded Camera & Multi-Protocol IP Stream Engine
Smart Safety Construction Site Monitoring Platform

Provides universal 0-lag video capture from:
- Wireless smartphone cameras (IP Webcam, DroidCam, etc.)
- USB webcams and virtual camera devices
- RTSP / HTTP / MJPEG network surveillance streams

Engineered with dual-engine architecture:
- Engine A: High-speed OpenCV FFMPEG hardware accelerated capture
- Engine B: Native Python MJPEG & Snapshot fallback parser for bulletproof network compatibility
"""

import cv2
import time
import socket
import urllib.request
import urllib.error
import threading
import numpy as np
from typing import Tuple, Optional, Union, List


def normalize_stream_url(raw_url: str) -> List[str]:
    """
    Normalizes user-entered stream addresses and generates standard candidate endpoints.
    Handles bare IPs, missing http://, trailing slashes, dot-instead-of-colon port typos,
    and various camera apps (IP Webcam, DroidCam, EpocCam).
    """
    import re

    if isinstance(raw_url, int):
        return [raw_url]

    url = str(raw_url).strip()
    if not url:
        return []

    # If already RTSP or HTTPS
    if url.startswith("rtsp://") or url.startswith("https://"):
        return [url]

    # Prepend http:// if missing
    if not url.startswith("http://"):
        url = "http://" + url

    # --- Auto-correct common typo: dot instead of colon before port number ---
    # Matches http://A.B.C.D.PORT/... where PORT is 1024-65535
    # e.g. http://10.35.132.182.8080/video  →  http://10.35.132.182:8080/video
    dot_port_pattern = re.compile(
        r'^(https?://)(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\.(\d{4,5})(/.*)?' 
    )
    m = dot_port_pattern.match(url)
    if m:
        scheme, ip, port, path = m.group(1), m.group(2), m.group(3), m.group(4) or ""
        url = f"{scheme}{ip}:{port}{path}"

    clean = url.rstrip("/")
    base = clean
    for ep in ["/video", "/videofeed", "/mjpegfeed", "/mjpeg", "/shot.jpg", "/live", "/video.mjpg"]:
        if base.lower().endswith(ep):
            base = base[:-len(ep)].rstrip("/")
            break

    candidates = [
        clean,
        f"{base}/video",
        f"{base}/shot.jpg",
        f"{base}/videofeed",
        f"{base}/mjpegfeed",
        base
    ]
    seen = set()
    result = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return result


def check_socket_open(host: str, port: int, timeout: float = 0.8) -> Tuple[bool, str]:
    """
    Fast non-blocking socket test to verify if host:port is listening.
    Returns: (is_reachable: bool, diagnostic_msg: str)
    """
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        res = s.connect_ex((host, int(port)))
        s.close()
        if res == 0:
            return True, "Port listening"
        elif res == 10013:
            # WSAEACCES: Local security policy or sandbox restricted raw socket creation.
            # Do not block higher-level HTTP/OpenCV probes.
            return True, "Security policy restricted raw socket (WSAEACCES) - continuing probe"
        elif res in (10061, 10060, 10035):
            return False, f"Port {port} closed or timed out (WSAE: {res})"
        else:
            return False, f"Socket error code {res}"
    except Exception as e:
        return False, str(e)


def test_stream_connection(raw_url: str, timeout: float = 1.0) -> Tuple[bool, str, str]:
    """
    Rapidly tests connection to the user's camera address across candidate endpoints.
    Returns: (success, working_url, diagnostic_message)
    """
    candidates = normalize_stream_url(raw_url)
    if not candidates:
        return False, "", "Empty or invalid stream URL provided."

    for target in candidates:
        if isinstance(target, int):
            backend = cv2.CAP_DSHOW if hasattr(cv2, 'CAP_DSHOW') else cv2.CAP_ANY
            cap = cv2.VideoCapture(target, backend)
            if not cap.isOpened() and backend != cv2.CAP_ANY:
                cap = cv2.VideoCapture(target)
            if cap.isOpened():
                ret, _ = cap.read()
                cap.release()
                if ret:
                    return True, str(target), f"Local webcam #{target} is active and ready."
            return False, str(target), f"Cannot open local webcam #{target}."

        # Quick socket check first if http
        if target.startswith("http://"):
            try:
                from urllib.parse import urlparse
                parsed = urlparse(target)
                h = parsed.hostname
                p = parsed.port or 80
                is_open, msg = check_socket_open(h, p, timeout=0.8)
                if not is_open:
                    continue
            except Exception:
                pass

        # Quick HTTP probe for network URLs
        if target.startswith("http://") or target.startswith("https://"):
            try:
                req = urllib.request.Request(
                    target, 
                    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) OpenCV-Client'}
                )
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    status = resp.status
                    content_type = resp.headers.get('Content-Type', '').lower()
                    if status == 200:
                        if "image/jpeg" in content_type or "multipart" in content_type:
                            return True, target, f"Connected to camera stream ({content_type}) at {target}"
                        return True, target, f"Reachable HTTP endpoint at {target}"
            except Exception:
                continue

        # Test with OpenCV as fallback for RTSP or unparsed HTTP
        try:
            cap = cv2.VideoCapture(target, cv2.CAP_FFMPEG) if hasattr(cv2, 'CAP_FFMPEG') else cv2.VideoCapture(target)
            if cap.isOpened():
                ret, _ = cap.read()
                cap.release()
                if ret:
                    return True, target, f"Connected via OpenCV backend to {target}"
                cap.release()
        except Exception:
            pass

    return False, raw_url, "Unable to reach camera server. Ensure 'Start server' is tapped in IP Webcam app."


class ThreadedCamera:
    """
    Universal High-Performance Low-Latency Camera Stream.
    Automatically resolves endpoints and uses OpenCV FFMPEG or native MJPEG reader.
    """
    def __init__(self, src: Union[int, str]):
        self.raw_src = src
        self.resolved_url: Union[int, str] = src
        self.ret = False
        self.frame: Optional[np.ndarray] = None
        self.stopped = False
        self.lock = threading.Lock()
        self.fps = 0.0
        self._frame_count = 0
        self._fps_start = time.time()
        self.engine_mode = "unknown"

        # Resolve candidate endpoints if string
        candidates = normalize_stream_url(src) if isinstance(src, str) else [src]

        # Probe candidates to find working source
        self.cap = None
        self._http_stream = None

        for cand in candidates:
            if isinstance(cand, int):
                # On Windows, DirectShow (CAP_DSHOW) provides hardware zero-lag capture without MSMF buffer latency
                backend = cv2.CAP_DSHOW if hasattr(cv2, 'CAP_DSHOW') else cv2.CAP_ANY
                cap = cv2.VideoCapture(cand, backend)
                if not cap.isOpened() and backend != cv2.CAP_ANY:
                    cap = cv2.VideoCapture(cand)
                if cap.isOpened():
                    try:
                        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
                        cap.set(cv2.CAP_PROP_FPS, 60)
                    except Exception:
                        pass
                    ret, frame = cap.read()
                    if ret and frame is not None:
                        self.cap = cap
                        self.resolved_url = cand
                        self.ret = True
                        self.frame = frame
                        self.engine_mode = "opencv_dshow"
                        break
                    cap.release()
            else:
                # Fast socket accessibility check for HTTP URLs to prevent OpenCV network hanging
                if str(cand).startswith("http://"):
                    try:
                        from urllib.parse import urlparse
                        parsed = urlparse(cand)
                        h = parsed.hostname
                        p = parsed.port or 80
                        is_open, diag_msg = check_socket_open(h, p, timeout=0.8)
                        if not is_open:
                            self.last_error_reason = diag_msg
                            continue
                    except Exception as e:
                        self.last_error_reason = str(e)

                # 1. Try OpenCV with FFMPEG
                try:
                    cap = cv2.VideoCapture(cand, cv2.CAP_FFMPEG) if hasattr(cv2, 'CAP_FFMPEG') else cv2.VideoCapture(cand)
                    if cap.isOpened():
                        # Try reading 1 frame to confirm active feed
                        for _ in range(3):
                            ret, frame = cap.read()
                            if ret and frame is not None:
                                self.cap = cap
                                self.resolved_url = cand
                                self.ret = True
                                self.frame = frame
                                self.engine_mode = "opencv_ffmpeg"
                                break
                            time.sleep(0.08)
                        if self.ret:
                            break
                        cap.release()
                except Exception:
                    pass

                # 2. Try Python Native MJPEG / Snapshot Stream Probe
                if cand.startswith("http://") or cand.startswith("https://"):
                    try:
                        req = urllib.request.Request(
                            cand, 
                            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) OpenCV-Client'}
                        )
                        stream = urllib.request.urlopen(req, timeout=1.2)
                        content_type = stream.headers.get('Content-Type', '').lower()
                        
                        if "image/jpeg" in content_type:
                            # Single snapshot endpoint (e.g. /shot.jpg)
                            data = stream.read()
                            stream.close()
                            arr = np.frombuffer(data, dtype=np.uint8)
                            img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                            if img is not None:
                                self.resolved_url = cand
                                self.ret = True
                                self.frame = img
                                self.engine_mode = "python_snapshot"
                                break
                        elif "multipart" in content_type:
                            # Multipart MJPEG stream (e.g. /video)
                            self._http_stream = stream
                            self.resolved_url = cand
                            self.engine_mode = "python_mjpeg"
                            # Read initial frame
                            initial_frame = self._read_one_mjpeg_frame(stream)
                            if initial_frame is not None:
                                self.ret = True
                                self.frame = initial_frame
                                break
                    except Exception:
                        pass

        # Start background worker thread
        if self.ret:
            self.thread = threading.Thread(target=self._worker_loop, daemon=True, name="ThreadedCameraWorker")
            self.thread.start()

    def _read_one_mjpeg_frame(self, stream) -> Optional[np.ndarray]:
        """Extracts a single JPEG frame from an active multipart HTTP stream."""
        try:
            bytes_buf = b''
            for _ in range(150):  # Read chunks up to ~150KB
                chunk = stream.read(1024)
                if not chunk:
                    break
                bytes_buf += chunk
                a = bytes_buf.find(b'\xff\xd8')  # JPEG Start of Image (SOI)
                b = bytes_buf.find(b'\xff\xd9')  # JPEG End of Image (EOI)
                if a != -1 and b != -1 and b > a:
                    jpg = bytes_buf[a:b+2]
                    frame = cv2.imdecode(np.frombuffer(jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
                    return frame
        except Exception:
            pass
        return None

    def _worker_loop(self):
        """Dedicated background capture loop ensuring 0 buffer latency."""
        while not self.stopped:
            if self.engine_mode.startswith("opencv"):
                if self.cap is None or not self.cap.isOpened():
                    time.sleep(0.05)
                    continue

                ret, frame = self.cap.read()
                if ret and frame is not None:
                    with self.lock:
                        self.ret = True
                        self.frame = frame
                        self._frame_count += 1
                        
                        elapsed = time.time() - self._fps_start
                        if elapsed >= 1.0:
                            self.fps = self._frame_count / elapsed
                            self._frame_count = 0
                            self._fps_start = time.time()
                else:
                    time.sleep(0.002)

            elif self.engine_mode == "python_mjpeg":
                try:
                    if self._http_stream is None:
                        req = urllib.request.Request(
                            self.resolved_url, 
                            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) OpenCV-Client'}
                        )
                        self._http_stream = urllib.request.urlopen(req, timeout=3.0)

                    frame = self._read_one_mjpeg_frame(self._http_stream)
                    if frame is not None:
                        with self.lock:
                            self.ret = True
                            self.frame = frame
                            self._frame_count += 1
                            elapsed = time.time() - self._fps_start
                            if elapsed >= 1.0:
                                self.fps = self._frame_count / elapsed
                                self._frame_count = 0
                                self._fps_start = time.time()
                    else:
                        time.sleep(0.01)
                except Exception:
                    self._http_stream = None
                    time.sleep(0.1)

            elif self.engine_mode == "python_snapshot":
                try:
                    req = urllib.request.Request(
                        self.resolved_url, 
                        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) OpenCV-Client'}
                    )
                    with urllib.request.urlopen(req, timeout=1.5) as resp:
                        data = resp.read()
                    frame = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
                    if frame is not None:
                        with self.lock:
                            self.ret = True
                            self.frame = frame
                            self._frame_count += 1
                            elapsed = time.time() - self._fps_start
                            if elapsed >= 1.0:
                                self.fps = self._frame_count / elapsed
                                self._frame_count = 0
                                self._fps_start = time.time()
                    time.sleep(0.02)  # Snapshot rate ~30 FPS
                except Exception:
                    time.sleep(0.1)

    def read(self) -> Tuple[bool, Optional[np.ndarray]]:
        """Returns the freshest real-time frame without waiting for buffer flushes."""
        with self.lock:
            if self.frame is not None:
                return self.ret, self.frame.copy()
            return self.ret, None

    def isOpened(self) -> bool:
        return self.ret and not self.stopped

    def get_fps(self) -> float:
        return self.fps if self.fps > 0 else 30.0

    def get_resolved_url(self) -> str:
        return str(self.resolved_url)

    def get_engine_name(self) -> str:
        return self.engine_mode

    def get_diagnostic_reason(self) -> str:
        return getattr(self, 'last_error_reason', 'Awaiting camera server connection on port 8080')


    def release(self):
        """Cleanly terminates thread and closes camera/stream connection."""
        self.stopped = True
        try:
            if hasattr(self, 'thread') and self.thread.is_alive():
                self.thread.join(timeout=0.5)
        except Exception:
            pass
        try:
            if self.cap is not None and self.cap.isOpened():
                self.cap.release()
        except Exception:
            pass
        try:
            if self._http_stream is not None:
                self._http_stream.close()
        except Exception:
            pass
