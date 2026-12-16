"""Compare small mono 16-bit PCM WAV fixtures locally. Python 3.9+."""
import argparse
import hashlib
import wave
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def manifest(folder):
    files = sorted(folder.glob("*.wav"))
    if not files:
        raise ValueError("No WAV files found")
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files)

def read_audio(path):
    with wave.open(str(path)) as wav:
        if (wav.getnchannels(), wav.getsampwidth(), wav.getcomptype()) != (1, 2, "NONE"):
            raise ValueError(f"Expected mono 16-bit PCM in {path}")
        data = wav.readframes(wav.getnframes())
        if not data or len(data) != 2 * wav.getnframes():
            raise ValueError(f"Empty or truncated WAV in {path}")
        return wav.getframerate(), data

def locate(whole, part):
    """Find the first occurrence on a two-byte sample boundary."""
    if not part:
        return None
    pos = whole.find(part)
    while pos >= 0 and pos % 2:
        pos = whole.find(part, pos + 1)
    return None if pos < 0 else pos // 2

def compare(folder):
    clips = {p.name: read_audio(p) for p in sorted(folder.glob("*.wav"))}
    for a, b in combinations(clips, 2):
        rate, x = clips[a]
        other, y = clips[b]
        if rate != other:
            yield f"{a} / {b} skipped (different rates)"
            continue
        if x == y:
            yield f"{a} = {b} (identical PCM)"
            continue
        if len(x) < len(y):
            a, b, x, y = b, a, y, x
        frame = locate(x, y)
        if frame is not None:
            yield f"{b} in {a} at {frame/rate:.3f}-{(frame+len(y)//2)/rate:.3f} s"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=ROOT / "evidence")
    parser.add_argument("--manifest", action="store_true", help="Print file hashes only")
    parser.add_argument("--check", action="store_true", help="Compare with bundled baseline")
    args = parser.parse_args()
    hashes = manifest(args.folder)
    if args.check:
        if hashes != (ROOT / "SHA256SUMS").read_text():
            raise SystemExit("Manifest mismatch. Check filenames and bytes.")
        print("Manifest verified")
    if args.manifest:
        print(hashes, end="")
    else:
        print(*compare(args.folder), sep="\n")
