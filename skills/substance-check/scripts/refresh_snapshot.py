"""Read the latest published Substance Check snapshot without installing it."""
import hashlib
import json
import re
import shutil
import stat
import subprocess
import tempfile
import time
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPO = "mchalakov/substance-check"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES = f"https://github.com/{REPO}/releases/download"
SHA = re.compile(r"[0-9a-f]{40}")
MAX_BYTES = 10 * 1024 * 1024
REQUIRED = {
    "substance-index.tsv", "independent-extraction.tsv",
    "independent-product-rows.tsv", "food-and-beverages.tsv",
    "sources.md", "signal-register.md", "test-procedure.md",
    "snapshot-revision.md",
}


def revision(root):
    try:
        value = (root / "references/snapshot-revision.md").read_text(encoding="utf-8")
        match = re.search(r"^Commit: ([0-9a-f]{40})$", value, re.M)
        return match.group(1) if match else None
    except (OSError, UnicodeError):
        return None


def fetch(url):
    # Fixed public URLs only. No credentials or user input. Do not retry denied access.
    return subprocess.run(
        ["curl", "-q", "--fail", "--silent", "--show-error", "--location",
         "--proto", "=https", "--proto-redir", "=https", "--max-redirs", "5",
         "--connect-timeout", "8", "--max-time", "25",
         "--max-filesize", str(MAX_BYTES), "--header", "Cache-Control: no-cache",
         url],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    ).stdout


def release_identity(data):
    sha = data.get("target_commitish")
    tag = data.get("tag_name")
    if (not isinstance(sha, str) or not SHA.fullmatch(sha)
            or tag != "skill-" + sha[:12] or data.get("draft") or data.get("prerelease")):
        raise ValueError("Invalid public release identity")
    assets = {a.get("name"): a for a in data.get("assets", []) if isinstance(a, dict)}
    for name in ("substance-check.zip", "SHA256SUMS.txt"):
        if name not in assets:
            raise ValueError("Required release asset missing")
        if assets[name].get("browser_download_url") != f"{RELEASES}/{tag}/{name}":
            raise ValueError("Unexpected release asset URL")
    size = assets["substance-check.zip"].get("size")
    if not isinstance(size, int) or not 0 < size <= MAX_BYTES:
        raise ValueError("Invalid ZIP size")
    return sha, tag, size


def verify_checksum(data, manifest):
    hashes = re.findall(r"^([0-9a-fA-F]{64})[ \t]+\*?substance-check\.zip$", manifest, re.M)
    if len(hashes) != 1 or hashlib.sha256(data).hexdigest() != hashes[0].lower():
        raise ValueError("ZIP checksum mismatch")


def extract_reference_files(archive, dest, expected):
    # Never extract SKILL.md, scripts or any other executable content.
    # Reject unsafe members, duplicates, links and oversized archives.
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        if len(infos) > 250 or sum(i.file_size for i in infos) > MAX_BYTES:
            raise ValueError("Archive exceeds limits")
        seen = set()
        selected = {}
        for info in infos:
            raw = info.filename
            p = PurePosixPath(raw)
            mode = (info.external_attr >> 16) & 0xFFFF
            if (p.is_absolute() or "\\" in raw or ".." in p.parts
                    or not p.parts or p.parts[0] != "substance-check"
                    or raw in seen or stat.S_ISLNK(mode)
                    or (stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR))):
                raise ValueError("Unsafe ZIP member")
            seen.add(raw)
            if info.is_dir():
                continue
            if p.parts == ("substance-check", "GUIDELINES.md"):
                rel = "GUIDELINES.md"
            elif (len(p.parts) == 3 and p.parts[1] == "references"
                    and re.fullmatch(r"[A-Za-z0-9_.-]+\.(md|tsv)", p.name)):
                rel = f"references/{p.name}"
            else:
                continue
            if rel in selected:
                raise ValueError("Duplicate reference path")
            selected[rel] = z.read(info).decode("utf-8")
        if "GUIDELINES.md" not in selected or not all(
                f"references/{name}" in selected for name in REQUIRED):
            raise ValueError("Required snapshot files missing")
        if not selected["GUIDELINES.md"].rstrip().endswith(
                "<!-- END SUBSTANCE CHECK GUIDELINES -->"):
            raise ValueError("Guidelines incomplete")
        if not re.search(r"^Commit: " + re.escape(expected) + r"$",
                         selected["references/snapshot-revision.md"], re.M):
            raise ValueError("Snapshot revision mismatch")
        for rel, content in selected.items():
            output = dest / rel
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(content, encoding="utf-8")


def refresh(root=ROOT, fetcher=fetch):
    local = revision(root)
    work = None
    try:
        metadata = json.loads(fetcher(f"{API}?refresh={time.time_ns()}"))
        sha, tag, size = release_identity(metadata)
        if sha == local:
            return {"status": "CURRENT SNAPSHOT", "revision": local, "root": str(root)}
        manifest = fetcher(f"{RELEASES}/{tag}/SHA256SUMS.txt").decode("utf-8")
        data = fetcher(f"{RELEASES}/{tag}/substance-check.zip")
        if len(data) != size:
            raise ValueError("ZIP size mismatch")
        verify_checksum(data, manifest)
        work = Path(tempfile.mkdtemp(prefix="substance-check-"))
        archive = work / "snapshot.zip"
        archive.write_bytes(data)
        dest = work / "snapshot"
        dest.mkdir()
        extract_reference_files(archive, dest, sha)
        archive.unlink()
        return {"status": "LIVE", "revision": sha, "root": str(dest)}
    except (OSError, ValueError, UnicodeError, TypeError, KeyError, AttributeError,
            subprocess.SubprocessError, zipfile.BadZipFile, RuntimeError) as exc:
        if work is not None:
            shutil.rmtree(work, ignore_errors=True)
        # Keep error output concise and do not echo remote text or shell output.
        reason = "Public release check or snapshot verification failed"
        if isinstance(exc, subprocess.CalledProcessError):
            reason = f"Public HTTPS request failed (curl exit {exc.returncode})"
        elif isinstance(exc, subprocess.TimeoutExpired):
            reason = "Public HTTPS request timed out"
        elif isinstance(exc, FileNotFoundError):
            reason = "Required local tool or file unavailable"
        elif isinstance(exc, ValueError) and type(exc) is ValueError:
            reason = str(exc) if str(exc) in {
                "Invalid public release identity", "Required release asset missing",
                "Unexpected release asset URL", "Invalid ZIP size",
                "ZIP checksum mismatch", "ZIP size mismatch", "Archive exceeds limits",
                "Unsafe ZIP member", "Duplicate reference path", "Required snapshot files missing",
                "Guidelines incomplete", "Snapshot revision mismatch",
            } else reason
        return {"status": "OFFLINE SNAPSHOT", "revision": local or "unknown",
                "root": str(root), "reason": reason}


if __name__ == "__main__":
    print(json.dumps(refresh(), ensure_ascii=False))
