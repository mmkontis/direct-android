"""Replace only the Direct launcher images, keeping other APK records aligned."""
import io
from pathlib import Path
import struct
import sys
import zipfile

src, png, xml = map(Path, sys.argv[1:4])
icons = {"res/j_8.png": png.read_bytes(), "res/kb.xml": xml.read_bytes()}
with zipfile.ZipFile(src) as original:
    assert set(icons) < set(original.namelist())
    if len(sys.argv) == 5:
        with zipfile.ZipFile(sys.argv[4]) as result:
            assert len(result.namelist()) == len(set(result.namelist()))
            assert set(original.namelist()) == set(result.namelist())
            changed = {n for n in result.namelist() if result.read(n) != original.read(n)}
            assert changed == set(icons), changed
            for n, data in icons.items():
                assert result.read(n) == data
            print(f"Verified {len(result.namelist()) - 2} unchanged entries and both new icon layers")
        sys.exit()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", allowZip64=False) as out:
        for info in sorted(original.infolist(), key=lambda i: i.header_offset):
            pos = info.header_offset
            name = info.filename
            if name in icons:
                dest = zipfile.ZipInfo(name, info.date_time)
                dest.compress_type = info.compress_type
                if dest.compress_type == zipfile.ZIP_STORED:
                    buf.write(bytes((-(buf.tell() + 30 + len(name))) % 4))
                out.writestr(dest, icons[name])
                continue
            original.fp.seek(pos)
            header = original.fp.read(30)
            n, extra = struct.unpack_from("<HH", header, 26)
            length = 30 + n + extra + info.compress_size
            if info.flag_bits & 8:
                original.fp.seek(pos + length)
                length += 16 if original.fp.read(4) == b"PK\x07\x08" else 12
            if info.compress_type == zipfile.ZIP_STORED:
                align = 16384 if name.endswith(".so") else 4
                buf.write(bytes((pos - buf.tell()) % align))
            original.fp.seek(pos)
            info.header_offset = buf.tell()
            buf.write(original.fp.read(length))
            out.filelist.append(info)
            out.NameToInfo[name] = info
            out.start_dir = buf.tell()
    sys.stdout.buffer.write(buf.getbuffer())
