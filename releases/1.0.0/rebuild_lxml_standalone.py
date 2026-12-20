"""Standalone rebuild of lxml 6.1.3 against a modified libiconv.

This helper uses only the materials in the corresponding-source package and
documented public build prerequisites. It does not import or read any private
application repository.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

MARKER = "PARSEYOURRFP_LIBICONV_REBUILD_MARKER"
LXML_PYDS = (
    "builder.cp312-win_amd64.pyd",
    "etree.cp312-win_amd64.pyd",
    "objectify.cp312-win_amd64.pyd",
    "sax.cp312-win_amd64.pyd",
    "_elementpath.cp312-win_amd64.pyd",
    "html/diff.cp312-win_amd64.pyd",
    "html/_difflib.cp312-win_amd64.pyd",
)
REQUIRED_ARCHIVES = (
    "winlibs-libiconv-880a1fa8b5581e37e136a7b051947d3ea39097b6.tar.gz",
    "libxml2-win-binaries-2026.05.17.tar.gz",
    "libiconv-1.17.tar.gz",
    "lxml-6.1.3.tar.gz",
    "iconv-1.17.1.win64.zip",
    "libxml2-2.11.9.win64.zip",
    "libxslt-1.1.45.win64.zip",
    "zlib-1.3.2.win64.zip",
)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_materials(materials: Path) -> list[str]:
    problems: list[str] = []
    manifest_path = materials / "MANIFEST.json"
    if not manifest_path.is_file():
        return [f"MANIFEST.json is missing from {materials}"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return ["MANIFEST.json is not valid JSON"]
    recorded = {item.get("file"): item for item in manifest.get("archives", [])}
    for name in REQUIRED_ARCHIVES:
        path = materials / name
        item = recorded.get(name)
        if not path.is_file():
            problems.append(f"Required archive is missing: {name}")
            continue
        if item is None:
            problems.append(f"MANIFEST.json does not record {name}")
            continue
        digest = file_sha256(path)
        if digest != item.get("sha256"):
            problems.append(f"{name} hash {digest} does not match MANIFEST.json")
        if path.stat().st_size != item.get("bytes"):
            problems.append(f"{name} size does not match MANIFEST.json")
    libiconv = manifest.get("libiconv") or {}
    if libiconv.get("winlibs_commit") != "880a1fa8b5581e37e136a7b051947d3ea39097b6":
        problems.append("MANIFEST.json does not identify the winlibs libiconv commit")
    if libiconv.get("windows_revision") != "1.17.1" or libiconv.get("gnu_version") != "1.17":
        problems.append("MANIFEST.json does not identify GNU libiconv 1.17 / Windows 1.17.1")
    if libiconv.get("win_binaries_release") != "2026.05.17":
        problems.append("MANIFEST.json is not pinned to libxml2-win-binaries 2026.05.17")
    return problems


def _extract_tar(archive: Path, destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive, "r:*") as handle:
        handle.extractall(destination, filter="data")
    roots = [path for path in destination.iterdir() if path.is_dir()]
    if len(roots) != 1:
        raise RuntimeError(f"Expected one top-level directory in {archive.name}")
    return roots[0]


def _extract_zip(archive: Path, destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as handle:
        handle.extractall(destination)
    roots = [path for path in destination.iterdir() if path.is_dir()]
    if len(roots) != 1:
        raise RuntimeError(f"Expected one top-level directory in {archive.name}")
    return roots[0]


def _vs_install() -> Path:
    vswhere = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / (
        "Microsoft Visual Studio/Installer/vswhere.exe"
    )
    if not vswhere.is_file():
        raise RuntimeError("vswhere.exe is missing; Visual Studio C++ tools are required")
    completed = subprocess.run(
        [
            str(vswhere),
            "-latest",
            "-products",
            "*",
            "-requires",
            "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
            "-property",
            "installationPath",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    path = Path(completed.stdout.strip())
    if not path.is_dir():
        raise RuntimeError("Visual Studio C++ tools were not found")
    return path


def _msbuild(vs_root: Path) -> Path:
    candidate = vs_root / "MSBuild" / "Current" / "Bin" / "MSBuild.exe"
    if not candidate.is_file():
        raise RuntimeError(f"MSBuild.exe is missing under {vs_root}")
    return candidate


def _toolset(vs_root: Path) -> str:
    toolsets: list[str] = []
    for platform_dir in (vs_root / "MSBuild" / "Microsoft" / "VC").glob("v*/Platforms/x64/PlatformToolsets"):
        toolsets.extend(path.name for path in platform_dir.iterdir() if path.is_dir())
    versions = sorted(set(toolsets))
    if not versions:
        raise RuntimeError("No Visual Studio C++ platform toolset was found")
    preferred = [name for name in versions if name in {"v143", "v142", "v141"}]
    if preferred:
        return preferred[-1]
    return versions[-1]


def _windows_sdk() -> str:
    include_root = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Windows Kits" / "10" / "Include"
    versions = sorted(path.name for path in include_root.glob("10.*") if path.is_dir())
    if not versions:
        raise RuntimeError("A Windows 10/11 SDK is required to rebuild libiconv")
    return versions[-1]


def _apply_patch(libiconv_root: Path, patch_file: Path) -> None:
    # Apply from a directory that is not inside another Git repository.
    completed = subprocess.run(
        [
            "git",
            "apply",
            "--unsafe-paths",
            f"--directory={libiconv_root}",
            str(patch_file),
        ],
        cwd=str(Path(os.environ.get("TEMP", r"C:\Temp"))),
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(f"Could not apply libiconv.patch: {completed.stderr or completed.stdout}")
    project = libiconv_root / "MSVC17" / "libiconv_static" / "libiconv_static.vcxproj"
    text = project.read_text(encoding="utf-8", errors="replace")
    if "10.0.19041.0" not in text:
        raise RuntimeError("libiconv.patch did not update the MSVC17 static project")


def _modify_libiconv(libiconv_root: Path) -> None:
    iconv_c = libiconv_root / "source" / "lib" / "iconv.c"
    text = iconv_c.read_text(encoding="utf-8", errors="replace")
    if MARKER in text:
        return
    needle = "#include <iconv.h>"
    if needle not in text:
        raise RuntimeError("Could not find the libiconv modification site in iconv.c")
    declaration = (
        needle
        + "\n\nstatic volatile char parseyourrfp_libiconv_rebuild_marker[] = "
        + f'"{MARKER}";\n'
    )
    text = text.replace(needle, declaration, 1)
    open_site = "iconv_t iconv_open (const char* tocode, const char* fromcode)\n{"
    if open_site not in text:
        raise RuntimeError("Could not find iconv_open in the retained iconv.c")
    text = text.replace(
        open_site,
        open_site
        + "\n  if (parseyourrfp_libiconv_rebuild_marker[0] == 0)\n    return (iconv_t)(-1);",
        1,
    )
    iconv_c.write_text(text, encoding="utf-8", newline="\n")


def rebuild(
    *,
    materials: Path,
    work_dir: Path,
    python: Path,
    modify_libiconv: bool = True,
) -> dict:
    problems = verify_materials(materials)
    if problems:
        raise RuntimeError("Corresponding source is incomplete: " + "; ".join(problems))

    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True)

    win_binaries = _extract_tar(materials / "libxml2-win-binaries-2026.05.17.tar.gz", work_dir / "win-binaries")
    libiconv_root = _extract_tar(
        materials / "winlibs-libiconv-880a1fa8b5581e37e136a7b051947d3ea39097b6.tar.gz",
        work_dir / "libiconv-src",
    )
    _apply_patch(libiconv_root, win_binaries / "libiconv.patch")
    if modify_libiconv:
        _modify_libiconv(libiconv_root)

    vs_root = _vs_install()
    toolset = _toolset(vs_root)
    sdk = _windows_sdk()
    project = libiconv_root / "MSVC17" / "libiconv_static" / "libiconv_static.vcxproj"
    completed = subprocess.run(
        [
            str(_msbuild(vs_root)),
            str(project),
            "/p:Configuration=Release",
            "/p:Platform=x64",
            f"/p:PlatformToolset={toolset}",
            f"/p:WindowsTargetPlatformVersion={sdk}",
            "/m",
        ],
        cwd=str(project.parent),
        capture_output=True,
        text=True,
    )
    (work_dir / "libiconv-msbuild.log").write_text(
        completed.stdout + "\n" + completed.stderr, encoding="utf-8", errors="replace"
    )
    if completed.returncode != 0:
        raise RuntimeError("libiconv MSBuild failed; see libiconv-msbuild.log")

    built_lib = libiconv_root / "MSVC17" / "x64" / "lib" / "libiconv_a.lib"
    if not built_lib.is_file():
        matches = list((libiconv_root / "MSVC17").rglob("libiconv_a.lib"))
        if not matches:
            raise RuntimeError("Rebuilt libiconv_a.lib was not produced")
        built_lib = matches[0]

    iconv_root = _extract_zip(materials / "iconv-1.17.1.win64.zip", work_dir / "iconv")
    xml_root = _extract_zip(materials / "libxml2-2.11.9.win64.zip", work_dir / "libxml2")
    xslt_root = _extract_zip(materials / "libxslt-1.1.45.win64.zip", work_dir / "libxslt")
    zlib_root = _extract_zip(materials / "zlib-1.3.2.win64.zip", work_dir / "zlib")
    shutil.copy2(built_lib, iconv_root / "lib" / "iconv_a.lib")

    lxml_root = _extract_tar(materials / "lxml-6.1.3.tar.gz", work_dir / "lxml-src")
    include_dirs = os.pathsep.join(
        str(path)
        for path in (
            iconv_root / "include",
            xml_root / "include",
            xslt_root / "include",
            zlib_root / "include",
        )
    )
    library_dirs = os.pathsep.join(
        str(path)
        for path in (
            iconv_root / "lib",
            xml_root / "lib",
            xslt_root / "lib",
            zlib_root / "lib",
        )
    )
    env = os.environ.copy()
    env.pop("STATICBUILD", None)
    env["LXML_STATIC_INCLUDE_DIRS"] = include_dirs
    env["LXML_STATIC_LIBRARY_DIRS"] = library_dirs
    env["LXML_STATIC_CFLAGS"] = "/DLIBXML_STATIC /DLIBXSLT_STATIC /DLIBEXSLT_STATIC"
    completed = subprocess.run(
        [str(python), "setup.py", "build_ext", "--inplace", "--static"],
        cwd=str(lxml_root),
        env=env,
        capture_output=True,
        text=True,
    )
    (work_dir / "lxml-build.log").write_text(
        completed.stdout + "\n" + completed.stderr, encoding="utf-8", errors="replace"
    )
    if completed.returncode != 0:
        raise RuntimeError("lxml rebuild failed; see lxml-build.log")

    built_modules = {}
    search_roots = [lxml_root / "src" / "lxml", lxml_root / "lxml", lxml_root]
    for relative in LXML_PYDS:
        found = None
        for root in search_roots:
            candidate = root / relative
            if candidate.is_file():
                found = candidate
                break
        if found is None:
            matches = list(lxml_root.rglob(Path(relative).name))
            found = next((path for path in matches if path.is_file()), None)
        if found is None:
            raise RuntimeError(f"Rebuilt lxml module is missing: {relative}")
        built_modules[relative] = found

    marker_present = MARKER.encode("ascii") in built_modules["etree.cp312-win_amd64.pyd"].read_bytes()
    return {
        "work_dir": str(work_dir),
        "libiconv_library": str(iconv_root / "lib" / "iconv_a.lib"),
        "lxml_root": str(lxml_root),
        "modules": {key: str(value) for key, value in built_modules.items()},
        "modified_marker_present": marker_present,
        "toolset": toolset,
        "windows_sdk": sdk,
        "etree_sha256": file_sha256(built_modules["etree.cp312-win_amd64.pyd"]),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Rebuild lxml 6.1.3 from the retained corresponding-source package."
    )
    parser.add_argument(
        "--materials-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Directory that contains the retained archives and MANIFEST.json",
    )
    parser.add_argument("--work-dir", type=Path, default=None)
    parser.add_argument("--python", type=Path, default=Path(sys.executable))
    parser.add_argument("--unmodified", action="store_true")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args(argv)
    materials = args.materials_dir.resolve()
    if args.verify_only:
        problems = verify_materials(materials)
        if problems:
            for problem in problems:
                print(problem, file=sys.stderr)
            return 1
        print(f"Corresponding source materials verified: {materials}")
        return 0
    if args.work_dir is None:
        parser.error("--work-dir is required unless --verify-only is used")
    result = rebuild(
        materials=materials,
        work_dir=args.work_dir,
        python=args.python,
        modify_libiconv=not args.unmodified,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
