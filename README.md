# ParseYourRFP third-party source repository

This repository publishes the third-party corresponding source, relinking
materials, license texts, and component inventory for ParseYourRFP.

ParseYourRFP itself is proprietary software. This repository does **not**
contain ParseYourRFP application source code, and it does **not** place a
blanket license on the repository as a whole. Each third-party component
keeps its own license.

## Purpose

ParseYourRFP distributes third-party libraries, including libraries licensed
under the GNU Lesser General Public License. Recipients of a ParseYourRFP
release can use this repository to:

- obtain the exact corresponding source for the LGPL libraries in that release
- obtain the patches, build scripts, and pinned native libraries needed to
  rebuild or relink those libraries
- read the applicable third-party license texts and copyright notices
- review the public CycloneDX component SBOM for that release

## Historical release organization

Each ParseYourRFP version has its own Git tag and GitHub release.

| ParseYourRFP version | Git tag | GitHub release |
| --- | --- | --- |
| 1.0.0 | `v1.0.0` | ParseYourRFP 1.0.0 third-party corresponding source |

Version-specific documentation lives in `releases/<version>/`.

Large corresponding-source archives are published as GitHub release assets.
They are not stored as ordinary Git-tracked files. After a release is
published, download the assets from that version's GitHub release.

The first prepared release is **1.0.0**. Later releases will add another
`releases/<version>/` directory and another matching tag and GitHub release.
Earlier releases remain available.

## Licensing

This repository is a collection of third-party materials and supporting
documentation. No single license applies to every file.

- Qt, PySide6, and Shiboken materials are provided under the GNU Lesser
  General Public License version 3, with the accompanying GNU GPL texts
  required by that license.
- GNU libiconv materials are provided under the GNU Lesser General Public
  License version 2.1.
- Other third-party components retain the licenses identified in
  `releases/<version>/THIRD-PARTY-NOTICES.txt` and
  `releases/<version>/licenses/`.
- Supporting documentation written for this repository may be used to
  obtain, rebuild, and replace the covered third-party libraries.

See [docs/LICENSING.md](docs/LICENSING.md) for the component licensing
summary.

## Obtaining source and relinking materials

Start with [docs/OBTAINING-SOURCE.md](docs/OBTAINING-SOURCE.md).

For ParseYourRFP 1.0.0, see [releases/1.0.0/README.md](releases/1.0.0/README.md).

## Publication

GitHub tags and releases are created only after Product Manager approval.
This repository does not publish releases automatically.
