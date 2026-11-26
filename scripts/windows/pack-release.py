#!/usr/bin/env python3
"""The FFB Edition's Windows release archive.

    python -I scripts/windows/pack-release.py PREVIOUS.zip BUILD_DIR NEW.zip

Puts in NEW.zip: linuxloader.exe and lang/ from BUILD_DIR (a release build, its lang/ files with LF line endings),
README.md (the link's settings among others) and RELEASE.txt (the release notes) from the source, and ll-deps/ as
the previous release has it (the libraries are not built here). Then prints what changed from the previous release and
the SHA-256 of the archive and of the executable. NEW.zip must not exist yet.
"""
import hashlib
import os
import sys
import zipfile

SOURCE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    previous, build, new = sys.argv[1:4]
    for name in sorted(os.listdir(os.path.join(build, "lang"))):
        if b"\r\n" in open(os.path.join(build, "lang", name), "rb").read():
            sys.exit("lang/%s has CRLF line endings: the releases have them in LF" % name)

    with zipfile.ZipFile(previous) as old, zipfile.ZipFile(new, "x", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        out.write(os.path.join(build, "linuxloader.exe"), "linuxloader.exe")
        out.write(os.path.join(SOURCE, "README.md"), "README.md")
        out.write(os.path.join(SOURCE, "RELEASE.txt"), "RELEASE.txt")
        for name in sorted(os.listdir(os.path.join(build, "lang"))):
            out.write(os.path.join(build, "lang", name), "lang/" + name)
        for info in old.infolist():
            if info.filename.startswith("ll-deps/"):
                out.writestr(info, old.read(info.filename), compresslevel=9)

    with zipfile.ZipFile(previous) as old, zipfile.ZipFile(new) as out:
        a, b = set(old.namelist()), set(out.namelist())
        print("files: previous", len(a), "new", len(b), "only previous", sorted(a - b), "only new", sorted(b - a))
        changed = [n for n in sorted(a & b) if not n.endswith("/") and digest(old.read(n)) != digest(out.read(n))]
        print("changed:", changed)
        print("exe sha256:", digest(out.read("linuxloader.exe")))
        print("testzip:", out.testzip())
    print("zip size:", os.path.getsize(new))
    print("zip sha256:", digest(open(new, "rb").read()))


if __name__ == "__main__":
    main()
