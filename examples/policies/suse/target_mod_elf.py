import gzip
import io
import lzma

import magic
import zstandard
from elftools.elf.elffile import ELFFile


class TargetModElf:
    def __init__(self, filename):
        with open(filename, 'rb') as f:
            data = f.read()

        io_bytes = None

        mime = magic.detect_from_filename(filename)

        if "gzip" in mime.mime_type:
            io_bytes = io.BytesIO(gzip.decompress(data))
        elif "zstd" in mime.mime_type:
            dctx = zstandard.ZstdDecompressor()
            io_bytes = io.BytesIO(dctx.decompress(data))
        elif "x-xz" in mime.mime_type:
            io_bytes = io.BytesIO(lzma.decompress(data))
        # Kernel modules are x-object, while vmlinux is x-executable
        elif "x-object" in mime.mime_type or "x-executable" in mime.mime_type:
            io_bytes = io.BytesIO(data)
        else:
            raise RuntimeError(f"File {filename} with unknown format: {mime.mime_type}")

        self.elf = ELFFile(io_bytes)

        self.modinfo_deps = None
        modinfo_secndx = self.elf.get_section_index('.modinfo')
        if not modinfo_secndx is None:
            modinfo_sec = self.elf.get_section(modinfo_secndx)
            for line in modinfo_sec.data().split(b'\x00'):
                line = line.decode('utf-8')
                if not line:
                    continue
                line = line.split('=')
                if line[0] != 'depends':
                    continue
                if len(line) != 2:
                    raise ValueError('malformed .modinfo \"depends\" entry')
                # Normalized like the patched object's name.
                self.modinfo_deps = [dep.translate({ord("-"): ord("_")})
                                     for dep in line[1].split(',')]
                break
            if self.modinfo_deps is None:
                raise ValueError('no \"depends\" entry in .modinfo')

        self.elf_syms = {}
        for symtab_sec in self.elf.iter_sections('SHT_SYMTAB'):
            for sym in symtab_sec.iter_symbols():
                st_info = sym['st_info']
                if not sym.name or st_info['type'] == 'STT_SECTION':
                    continue
                if not sym.name in self.elf_syms:
                    self.elf_syms[sym.name] = [sym]
                else:
                    self.elf_syms[sym.name].append(sym)
