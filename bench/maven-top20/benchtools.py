"""Pinned Maven, the JDK a project names, the jk under test, and the host a row belongs to.

tools.toml next to this file names the Maven version the harness may run. At startup the latest
GA is checked (Maven metadata); an older pin or a failed check refuses the run unless the matching
flag is set. Maven is downloaded from Maven Central, checked against the `.sha512` Central
publishes beside it and unpacked under `$JK_BENCH_HOME/tools/maven/<version>`; it is invoked
directly, never a repo wrapper. JDKs come from `jk toolchain ensure jdk =temurin-<major>` (the `=`
binds the line: a bare `21` is a floor that a JDK 25 serves).

The jk under test is `$JK_BIN`, else the `jk` on PATH.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import tempfile
import tomllib
import urllib.error
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path

PIN = Path(__file__).resolve().parent / "tools.toml"
LEGACY_HOST = "bocabox"

MAVEN_METADATA = "https://repo1.maven.org/maven2/org/apache/maven/apache-maven/maven-metadata.xml"
MAVEN_DIST = "https://repo1.maven.org/maven2/org/apache/maven/apache-maven/{v}/apache-maven-{v}-bin.zip"

_GA = re.compile(r"\d+(?:\.\d+)*")


class JdkUnavailable(Exception):
    """The named JDK could not be ensured. `str(self)` is the row token."""

    def __init__(self, spec: str, detail: str = ""):
        self.spec = spec
        self.detail = detail.strip()
        super().__init__(f"jdk-unavailable: {spec}")


@dataclass(frozen=True)
class Tools:
    maven_version: str
    maven_bin: Path
    stale_tools: bool
    offline_tools: bool
    pin_path: Path

    def as_row(self) -> dict:
        return {
            "maven_version": self.maven_version,
            "maven_binary": str(self.maven_bin),
            "stale_tools": self.stale_tools,
            "offline_tools": self.offline_tools,
        }


def add_arguments(ap) -> None:
    ap.add_argument(
        "--allow-stale-tools",
        action="store_true",
        help="run even when tools.toml is older than the latest GA; record stale_tools on every row",
    )
    ap.add_argument(
        "--offline-tools",
        action="store_true",
        help="run when the latest-GA check cannot reach the network; record offline_tools on every row",
    )


def jk_binary() -> str:
    """The jk under test: `$JK_BIN`, else the `jk` on PATH. Refuses when there is none."""
    raw = os.environ.get("JK_BIN") or shutil.which("jk")
    if not raw or not Path(raw).is_file():
        raise SystemExit("refusing to run: no jk (set JK_BIN or put jk on PATH)")
    return str(Path(raw).resolve())


def bench_home() -> Path:
    raw = os.environ.get("JK_BENCH_HOME")
    if raw:
        return Path(raw).expanduser()
    xdg = os.environ.get("XDG_CACHE_HOME")
    base = Path(xdg).expanduser() if xdg else Path.home() / ".cache"
    return base / "jk-bench"


def scratch(override_var: str, harness: str) -> Path:
    """`$override_var` if set, else `$JK_BENCH_HOME/<harness>`."""
    raw = os.environ.get(override_var)
    path = Path(raw).expanduser() if raw else bench_home() / harness
    return path.resolve()


def read_pin(path: Path | None = None) -> dict[str, str]:
    path = path or PIN
    if not path.is_file():
        raise SystemExit(f"refusing to run: comparator pin {path} is missing")
    with path.open("rb") as fh:
        data = tomllib.load(fh)
    value = data.get("maven")
    if not isinstance(value, str) or not _GA.fullmatch(value):
        raise SystemExit(f"{path}: maven must be a GA version (digits and dots), not {value!r}")
    return {"maven": value}


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def _fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "jk-bench"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def latest_maven() -> str:
    xml = _fetch(MAVEN_METADATA).decode("utf-8", "replace")
    block = re.search(r"<versions>(.*?)</versions>", xml, re.S)
    versions = re.findall(r"<version>([^<]+)</version>", block.group(1) if block else xml)
    ga = [v for v in versions if _GA.fullmatch(v)]
    if not ga:
        raise RuntimeError(f"{MAVEN_METADATA} listed no GA versions")
    return max(ga, key=version_key)


def _check_fresh(pin: dict[str, str], *, allow_stale: bool, offline: bool) -> tuple[bool, bool]:
    """Return `(stale_tools, offline_tools)`. Refuse when the pin is older or the check fails."""
    try:
        latest = latest_maven()
    except (urllib.error.URLError, TimeoutError, OSError, RuntimeError) as e:
        if not offline:
            raise SystemExit(
                f"refusing to run: could not check the latest GA Maven ({e}).\n"
                "Pass --offline-tools to run the pin without that check; rows will record offline_tools."
            ) from e
        return False, True
    pinned = pin["maven"]
    if version_key(pinned) > version_key(latest):
        print(f"maven pin {pinned} is newer than the latest GA {latest}; running the pin", flush=True)
    if version_key(pinned) >= version_key(latest):
        return False, False
    if not allow_stale:
        raise SystemExit(
            f"refusing to run: maven pin {pinned} is older than the latest GA {latest}.\n"
            f"Bump {PIN} to the latest GA.\n"
            "Pass --allow-stale-tools to run this pin anyway; rows will record stale_tools."
        )
    return True, False


def _maven_bin(version: str) -> Path:
    return bench_home() / "tools" / "maven" / version / "bin" / "mvn"


def _version_line(binary: Path) -> str:
    proc = subprocess.run([str(binary), "--version"], capture_output=True, text=True, timeout=180)
    lines = [line.strip() for line in ((proc.stdout or "") + (proc.stderr or "")).splitlines() if line.strip()]
    if proc.returncode != 0 or not lines:
        raise SystemExit(f"refusing to run: {binary} --version failed (exit {proc.returncode})")
    return next((line for line in lines if line.startswith("Apache Maven ")), lines[0])


def _names_version(binary: Path, version: str) -> bool:
    return re.search(rf"(?<![\d.]){re.escape(version)}(?![\d.])", _version_line(binary)) is not None


def _provision_maven(version: str) -> Path:
    """Maven `version` under the bench home: downloaded once, its SHA-512 checked against Central's."""
    binary = _maven_bin(version)
    if binary.is_file():
        if _names_version(binary, version):
            return binary.resolve()
        raise SystemExit(f"refusing to run: {binary} exists but does not report {version}: {_version_line(binary)}")
    url = MAVEN_DIST.format(v=version)
    dest = binary.parent.parent
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".maven-", dir=dest.parent) as td:
        archive = Path(td) / "maven.zip"
        try:
            archive.write_bytes(_fetch(url))
            want = _fetch(url + ".sha512").decode().split()[0].strip().lower()
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            raise SystemExit(f"refusing to run: cannot download {url}: {e}") from e
        got = hashlib.sha512(archive.read_bytes()).hexdigest()
        if got != want:
            raise SystemExit(f"refusing to run: {url} has SHA-512 {got}, Central publishes {want}")
        out = Path(td) / "unpacked"
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                target = (out / info.filename).resolve()
                if not target.is_relative_to(out.resolve()):
                    raise SystemExit(f"refusing to run: {url} holds a path outside its root: {info.filename}")
                z.extract(info, out)
                mode = info.external_attr >> 16
                if mode and not info.is_dir():
                    target.chmod(mode & 0o777)
        top = out / f"apache-maven-{version}"
        if not (top / "bin" / "mvn").is_file():
            raise SystemExit(f"refusing to run: {url} has no apache-maven-{version}/bin/mvn")
        top.rename(dest)
    if not _names_version(binary, version):
        raise SystemExit(f"refusing to run: provisioning Maven {version} did not yield it: {_version_line(binary)}")
    return binary.resolve()


def resolve(*, allow_stale: bool = False, offline: bool = False) -> Tools:
    """The pinned Maven, provisioned and checked."""
    pin = read_pin()
    stale, off = _check_fresh(pin, allow_stale=allow_stale, offline=offline)
    return Tools(pin["maven"], _provision_maven(pin["maven"]), stale, off, PIN)


def _major_from_version(version: str) -> str:
    if version.startswith("1."):
        return version.split(".")[1]
    return version.split(".", 1)[0]


def spec_major(spec: str) -> str | None:
    match = re.search(r"(?:^|-)(\d+)(?:\.|$)", spec.strip())
    return match.group(1) if match else None


def jdk_major(home: Path) -> str | None:
    release = home / "release"
    if release.is_file():
        match = re.search(r'JAVA_VERSION="([^"]+)"', release.read_text(encoding="utf-8", errors="replace"))
        if match:
            return _major_from_version(match.group(1))
    line = java_version_line(home)
    match = re.search(r'version "([^"]+)"', line)
    return _major_from_version(match.group(1)) if match else None


def java_version_line(home: Path) -> str:
    binary = home / "bin" / "java"
    proc = subprocess.run([str(binary), "-version"], capture_output=True, text=True, timeout=60)
    text = (proc.stderr or "") + (proc.stdout or "")
    for line in text.splitlines():
        if line.strip() and not line.startswith("Picked up "):   # the JVM's banner for *_OPTIONS
            return line.strip()
    raise JdkUnavailable(str(home), "java -version produced no output")


def _accept_home(spec: str, home: Path) -> Path:
    if not (home / "bin" / "java").is_file():
        raise JdkUnavailable(spec, f"no bin/java under {home}")
    major = jdk_major(home)
    want = spec_major(spec)
    if not major or (want and major != want):
        raise JdkUnavailable(spec, f"JDK at {home} is major {major}, wanted {want or spec}")
    return home.resolve()


def ensure_jdk(spec: str) -> Path:
    """`jk toolchain ensure jdk =<spec>`: the last line it prints is the home. The `=` makes the
    request exact (a bare line is a floor jk may serve with a newer JDK); a different major than
    `spec` is a failure, not a substitute."""
    proc = subprocess.run([jk_binary(), "--no-ansi", "toolchain", "ensure", "jdk", "=" + spec],
                          capture_output=True, text=True, timeout=900)
    lines = [line.strip() for line in (proc.stdout or "").splitlines() if line.strip()]
    if proc.returncode != 0 or not lines:
        text = (proc.stdout or "") + "\n" + (proc.stderr or "")
        tail = next((line.strip() for line in reversed(text.splitlines()) if line.strip()), f"exit {proc.returncode}")
        raise JdkUnavailable(spec, tail)
    return _accept_home(spec, Path(lines[-1]).expanduser())


_HOST: dict | None = None


def _cpu_model() -> str:
    text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    for key in ("model name", "Model", "Hardware"):
        for line in text.splitlines():
            if line.lower().startswith(key.lower()) and ":" in line:
                value = line.split(":", 1)[1].strip()
                if value:
                    return value
    raise SystemExit("refusing to run: /proc/cpuinfo has no CPU model")


def _os_id() -> str:
    info: dict[str, str] = {}
    path = Path("/etc/os-release")
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                info[key] = value.strip().strip('"')
    if info.get("ID"):
        return info["ID"] + (f"-{info['VERSION_ID']}" if info.get("VERSION_ID") else "")
    system = platform.system().lower()
    if not system:
        raise SystemExit("refusing to run: cannot read an OS id")
    return system


def host_info() -> dict:
    global _HOST
    if _HOST is None:
        try:
            cpu = _cpu_model()
            mem = next(int(line.split()[1]) for line in Path("/proc/meminfo").read_text().splitlines() if line.startswith("MemTotal"))
        except (OSError, StopIteration, ValueError, IndexError) as e:
            raise SystemExit(f"refusing to run: cannot read host cpu/memory ({e})") from e
        try:
            proc = Path("/proc/version").read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            raise SystemExit(f"refusing to run: cannot read /proc/version ({e})") from e
        cores = os.cpu_count()
        if not cores:
            raise SystemExit("refusing to run: os.cpu_count() is empty")
        _HOST = {
            "cpu": cpu,
            "logical_cpus": cores,
            "ram_gib": round(mem / 1024 / 1024),
            "os": _os_id(),
            "kernel": platform.release(),
            "wsl": "microsoft" in proc.lower(),
        }
    return dict(_HOST)


def host_id(info: dict | None = None) -> str:
    override = os.environ.get("JK_BENCH_HOST")
    if override:
        return override
    info = info or host_info()
    blob = f"{info['cpu']}\n{info['logical_cpus']}\n{info['ram_gib']}\n{info['os']}"
    return hashlib.sha256(blob.encode()).hexdigest()[:12]


def host_summary(info: dict | None = None) -> str:
    info = info or host_info()
    wsl = "WSL" if info["wsl"] else "not WSL"
    return (
        f"{info['cpu']} ({info['logical_cpus']} logical CPUs, {info['ram_gib']} GiB RAM), "
        f"{info['os']}, kernel {info['kernel']}, {wsl}"
    )


def row_host(row: dict) -> str:
    hid = row.get("host_id")
    return hid if isinstance(hid, str) and hid else LEGACY_HOST


def stamp(tools: Tools | None = None) -> dict:
    info = host_info()
    row = {"host_id": host_id(info), "host": info}
    if tools is not None:
        row.update(tools.as_row())
    return row


def _sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def _git_head(repo: Path) -> str:
    if not (repo / ".git").exists():
        return ""
    proc = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True)
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _daemon_commit() -> str:
    """The commit jkd reports in `jk daemon status` (`identity.commit`, abbreviated), or "". The
    daemon is started first: one that is not running reports no identity."""
    subprocess.run([jk_binary(), "daemon", "start"], capture_output=True, text=True, timeout=180)
    proc = subprocess.run([jk_binary(), "daemon", "status", "-O", "jsonl"], capture_output=True, text=True, timeout=180)
    for line in (proc.stdout or "").splitlines():
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        if data.get("type") == "daemon-status":
            return ((data.get("identity") or {}).get("commit") or data.get("buildId") or "").strip()
    return ""


_IDENTITY: dict | None = None


def jk_identity() -> dict:
    """Version from `jk --version`; commit from the one `jk daemon status` reports (in full from
    `$JK_SRC` when that checkout has it), or for a daemon that reports none the release tag in
    `$JK_SRC`. Refuses when neither gives a commit.
    """
    global _IDENTITY
    if _IDENTITY is not None:
        return dict(_IDENTITY)
    version = subprocess.run([jk_binary(), "--version"], capture_output=True, text=True, timeout=60)
    reported = (version.stdout or "").strip()
    if version.returncode != 0 or not reported:
        detail = (version.stderr or "").strip()
        raise SystemExit("refusing to run: `jk --version` did not report a version" + (f"\n{detail}" if detail else ""))
    # jkd names the commit it was built from; $JK_SRC (the jk checkout) gives its full id.
    src = Path(os.environ.get("JK_SRC", Path.home() / "src" / "oss" / "jk")).expanduser()
    short = _daemon_commit()
    if short:
        proc = subprocess.run(["git", "-C", str(src), "rev-parse", "--verify", "-q", short + "^{commit}"],
                              capture_output=True, text=True)
        commit = proc.stdout.strip() if proc.returncode == 0 else short
        source = "jkd"
    else:
        # A release whose daemon reports no commit: the published version's tag in $JK_SRC.
        tag = "v" + reported.split()[-1]
        proc = subprocess.run(["git", "-C", str(src), "rev-parse", "--verify", "-q", tag + "^{commit}"],
                              capture_output=True, text=True)
        commit = proc.stdout.strip() if proc.returncode == 0 else f"release {tag} (untagged)"
        source = "release"
    if not commit:
        raise SystemExit("refusing to run: cannot derive the jk commit from `jk daemon status` or git -C $JK_SRC")
    binary = jk_binary()
    daemon = Path(binary).parent / "jkd"
    _IDENTITY = {
        "jk_version": reported,
        "jk_commit": commit,
        "jk_source": source,
        "jk_binary": f"{binary} sha256:{_sha256_of(Path(binary))}",
        "jk_daemon": f"{daemon} sha256:{_sha256_of(daemon)}" if daemon.is_file() else "",
    }
    return dict(_IDENTITY)
