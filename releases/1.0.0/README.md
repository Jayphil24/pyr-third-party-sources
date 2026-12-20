# ParseYourRFP 1.0.0 third-party corresponding source

This directory contains the small supporting materials for the ParseYourRFP
1.0.0 third-party source release. The large source archives are GitHub
release assets for tag `v1.0.0`.

## Contents of this directory

- `SOURCE-OFFER.txt` — written corresponding-source offer
- `RELINKING.txt` — library replacement and relinking notes
- `MANIFEST.json` — pinned archive identities and hashes
- `REBUILD-LXML-LIBICONV.txt` — standalone rebuild instructions
- `rebuild_lxml_standalone.py` — standalone rebuild helper
- `THIRD-PARTY-NOTICES.txt` — collected third-party notices
- `THIRD-PARTY-SBOM.json` — public CycloneDX 1.6 component SBOM
- `licenses/` — applicable third-party license texts
- `SHA256SUMS.txt` — hashes of the 1.0.0 release archives

## Release archives

Download these files from the `v1.0.0` GitHub release and place them in one
directory with `MANIFEST.json`, `REBUILD-LXML-LIBICONV.txt`, and
`rebuild_lxml_standalone.py`:

- `libiconv-1.17.tar.gz`
- `winlibs-libiconv-880a1fa8b5581e37e136a7b051947d3ea39097b6.tar.gz`
- `libxml2-win-binaries-2026.05.17.tar.gz`
- `winlibs-libxml2-bb84678855e3407fc88180295c992f9c984e28e0.tar.gz`
- `winlibs-libxslt-c0076eaa6e0d1f99e01107e8db225a308eb1e543.tar.gz`
- `winlibs-zlib-0089522e62e6b5d4950e62bd20f0cb06a9288413.tar.gz`
- `iconv-1.17.1.win64.zip`
- `libxml2-2.11.9.win64.zip`
- `libxslt-1.1.45.win64.zip`
- `zlib-1.3.2.win64.zip`
- `lxml-6.1.3.tar.gz`
- `qtbase-everywhere-src-6.12.0.tar.xz`
- `qtsvg-everywhere-src-6.12.0.tar.xz`
- `qtimageformats-everywhere-src-6.12.0.tar.xz`
- `pyside-setup-everywhere-src-6.12.0.tar.xz`

Verify the archives with the hashes in `MANIFEST.json` or `SHA256SUMS.txt`.

## Rebuild

The rebuild materials use only this release package and documented public
build tools: Windows 10/11 x64, Visual Studio C++ x64, a Windows SDK,
CPython 3.12, setuptools, and Git. They do not require ParseYourRFP
proprietary source code.

```text
python rebuild_lxml_standalone.py --verify-only
python rebuild_lxml_standalone.py --work-dir C:\Temp\lxml-libiconv-rebuild --python C:\Python312\python.exe
```

See `REBUILD-LXML-LIBICONV.txt` for the complete procedure.

## Licensing

No single license applies to this directory. Each third-party component
retains its own license. See `THIRD-PARTY-NOTICES.txt` and `licenses/`.
