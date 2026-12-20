# Obtaining corresponding source and relinking materials

This repository is the public source location for the third-party libraries
distributed with ParseYourRFP.

## 1. Identify the ParseYourRFP version

Use the version of the installed ParseYourRFP application. The matching
source release uses the same version number and the Git tag `v<version>`.
For the first release, that tag is `v1.0.0`.

## 2. Read the version documentation

Open `releases/<version>/README.md` in this repository. That file lists:

- the written source offer
- the relinking notes
- the corresponding-source manifest
- the rebuild instructions
- the public SBOM
- the license notices

## 3. Download the GitHub release assets

Large source archives are attached to the matching GitHub release. They are
not stored in the Git history.

For ParseYourRFP 1.0.0, download every asset from the `v1.0.0` release and
place the files in one directory. Confirm each archive against
`MANIFEST.json` before rebuilding.

## 4. Replace or rebuild the libraries

- Qt, PySide6, and Shiboken are separate files in the installed application.
  A compatible replacement library can be copied over the installed file.
- lxml is loaded as separate Python extension modules. GNU libiconv is
  statically linked into those modules. Use the retained sources, patches,
  pinned native libraries, `REBUILD-LXML-LIBICONV.txt`, and
  `rebuild_lxml_standalone.py` to rebuild lxml.

The rebuild materials are independently usable. They do not require
ParseYourRFP proprietary source code.

## 5. Written offer

If a GitHub download is not practical, the version source offer describes
how to request the same materials from ParseYourRFP, LLC. The offer remains
valid for three years from the date the distribution was received.

Licensing contact: licenses@parseyourrfp.com
