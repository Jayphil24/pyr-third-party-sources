# Third-party component licensing

This document summarizes the third-party licensing terms that apply to
ParseYourRFP corresponding-source releases. It is not a license for
ParseYourRFP itself, and it is not a blanket license for this repository.

Individual third-party components retain their respective licenses. The
complete license texts and copyright notices for a given ParseYourRFP
version are stored in that version's release directory.

## LGPL libraries

ParseYourRFP 1.0.0 distributes these LGPL libraries:

| Component | Version | License |
| --- | --- | --- |
| Qt Core, Gui, Widgets, Network, Svg, OpenGL | 6.12.0 | LGPL-3.0 |
| PySide6-Essentials | 6.12.0 | LGPL-3.0 |
| Shiboken6 | 6.12.0 | LGPL-3.0 |
| GNU libiconv, Windows revision 1.17.1 | GNU 1.17 | LGPL-2.1 |

Qt Virtual Keyboard is not included.

The LGPL permits replacement of these libraries. Qt, PySide6, and Shiboken
are dynamically linked. GNU libiconv is statically linked into the lxml
6.1.3 Windows extension modules. Corresponding source and relinking
materials are provided so a recipient can rebuild or replace those
libraries without ParseYourRFP proprietary source code.

## Other distributed third-party components

ParseYourRFP 1.0.0 also distributes other third-party components, including
CPython, OpenSSL, lxml, cryptography and its bundled Rust crates, PDF
libraries, and related dependencies. Those components keep their own
licenses, including Apache-2.0, BSD, MIT, PSF, and other permissive terms
identified in the version notices.

cryptography 50.0.2 statically embeds OpenSSL 4.0.3. The cryptography Rust
component set includes cryptography-owned crates covered by the
cryptography Apache-2.0 OR BSD-3-Clause notices, third-party runtime crates,
and build-only crates that are not redistributed.

## Notices and SBOM

For each ParseYourRFP version:

- `THIRD-PARTY-NOTICES.txt` contains the collected third-party notices
- `licenses/` contains the applicable license texts
- `THIRD-PARTY-SBOM.json` is the public CycloneDX component inventory

The public SBOM lists third-party components only. It does not disclose
ParseYourRFP proprietary application internals.

## No repository-wide license

Do not treat this repository as MIT, Apache, GPL, or any other single
license. Use the license of the specific third-party component you are
copying, modifying, or redistributing.
