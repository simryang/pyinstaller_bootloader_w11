#!/usr/bin/env python3
"""
Custom bootloader wheel builder for PyInstaller
Includes detailed metadata in filename for GitHub distribution

Usage:
    python build_wheel_with_bootloader.py

Output example:
    PyInstaller-6.7.0+bootloader.win11.py311-py3-none-any.whl
"""
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def get_pyinstaller_version():
    """Get PyInstaller version from __init__.py"""
    init_file = Path(__file__).parent / "PyInstaller" / "__init__.py"
    with open(init_file, 'r', encoding='utf-8') as f:
        content = f.read()
        match = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]",
                          content)
        if match:
            return match.group(1)
    return "unknown"


def get_system_info():
    """Collect system information"""
    info = {
        'os': platform.system().lower(),
        'os_version': '',
        'python_version': (f"py{sys.version_info.major}"
                           f"{sys.version_info.minor}"),
        'architecture': platform.machine().lower(),
    }

    # Windows version detection
    if info['os'] == 'windows':
        if hasattr(platform, 'win32_ver'):
            _, build, _, _ = platform.win32_ver()
            try:
                build_num = int(build.split('.')[-1])
                if build_num >= 22000:
                    info['os_version'] = 'win11'
                else:
                    info['os_version'] = 'win10'
            except (ValueError, IndexError):
                info['os_version'] = 'win'
        else:
            info['os_version'] = 'win'
    elif info['os'] == 'linux':
        info['os_version'] = 'linux'
    elif info['os'] == 'darwin':
        info['os_version'] = 'macos'

    return info


def create_custom_wheel_name(base_version, system_info):
    """Create custom wheel filename

    Format: PyInstaller-{version}+bootloader.{os}.{py}-py3-none-any.whl
    Example: PyInstaller-6.7.0+bootloader.win11.py311-py3-none-any.whl
    """
    # PEP 440 local version identifier
    local_version = (f"bootloader.{system_info['os_version']}."
                     f"{system_info['python_version']}")
    custom_version = f"{base_version}+{local_version}"

    # Wheel filename format
    wheel_name = f"PyInstaller-{custom_version}-py3-none-any.whl"

    return wheel_name, custom_version


def build_custom_wheel():
    """Build custom wheel with bootloader"""
    repo_root = Path(__file__).parent

    print("=" * 70)
    print("PyInstaller Custom Bootloader Wheel Builder")
    print("=" * 70)

    # 1. Collect system information
    system_info = get_system_info()
    base_version = get_pyinstaller_version()

    print("\n[System Info]")
    print(f"   OS: {system_info['os_version']} ({system_info['os']})")
    print(f"   Python: {system_info['python_version']}")
    print(f"   Architecture: {system_info['architecture']}")
    print(f"   PyInstaller Version: {base_version}")

    # 2. Check bootloader
    bootloader_dir = (repo_root / "PyInstaller" / "bootloader" /
                      "Windows-64bit-intel")
    if not (bootloader_dir / "run.exe").exists():
        print("\n[WARNING] Bootloader not found.")
        print("Build bootloader first:")
        print("  cd bootloader")
        print("  python waf all\n")
        return False

    print("\n[OK] Bootloader verified")

    # Display bootloader file info
    bootloader_files = ["run.exe", "run_d.exe", "runw.exe", "runw_d.exe"]
    print("\n[Bootloader Files]")
    for bf in bootloader_files:
        bf_path = bootloader_dir / bf
        if bf_path.exists():
            size = bf_path.stat().st_size / 1024
            mtime = datetime.fromtimestamp(bf_path.stat().st_mtime)
            print(f"   * {bf} ({size:.1f} KB, "
                  f"{mtime.strftime('%Y-%m-%d %H:%M:%S')})")

    # 3. Build wheel with custom version
    custom_wheel_name, custom_version = create_custom_wheel_name(
        base_version, system_info)

    print("\n[Target Wheel]")
    print(f"   {custom_wheel_name}")

    # Temporarily modify __init__.py version
    init_file = repo_root / "PyInstaller" / "__init__.py"
    init_backup = init_file.with_suffix('.py.bak')

    try:
        # Backup
        shutil.copy2(init_file, init_backup)

        # Modify version
        with open(init_file, 'r', encoding='utf-8') as f:
            content = f.read()

        modified_content = re.sub(
            r"(__version__\s*=\s*['\"])([^'\"]+)(['\"])",
            rf"\g<1>{custom_version}\g<3>",
            content
        )

        with open(init_file, 'w', encoding='utf-8') as f:
            f.write(modified_content)

        print("\n[OK] Version temporarily modified")

        # 4. Build wheel
        print("\n[Building Wheel...]")
        subprocess.run(
            [sys.executable, "-m", "build", "--wheel", "--outdir", "dist"],
            cwd=repo_root,
            check=True,
            capture_output=False,
            text=True
        )

        # 5. Find built wheel and rename if needed
        dist_dir = repo_root / "dist"
        wheels = list(dist_dir.glob("*installer*.whl"))

        if not wheels:
            print("\n[ERROR] Wheel file not found.")
            return False

        # Get the most recently created wheel
        built_wheel = max(wheels, key=lambda x: x.stat().st_mtime)
        print(f"\n[Found] {built_wheel.name}")

        # Rename to target name if different
        final_wheel = dist_dir / custom_wheel_name
        if built_wheel != final_wheel:
            # Use shutil.move for cross-platform compatibility
            if final_wheel.exists():
                final_wheel.unlink()
            shutil.move(str(built_wheel), str(final_wheel))
            print(f"[Renamed] {custom_wheel_name}")
        else:
            final_wheel = built_wheel

        print("\n" + "=" * 70)
        print("[SUCCESS] Wheel built successfully!")
        print("=" * 70)
        print(f"\n[File] {final_wheel}")
        size_mb = final_wheel.stat().st_size / 1024 / 1024
        print(f"   Size: {size_mb:.2f} MB")

        # Usage instructions
        print("\n" + "=" * 70)
        print("[Usage]")
        print("=" * 70)

        print("\n1. Local installation:")
        print(f"   pip install {final_wheel}")

        print("\n2. GitHub Release installation:")
        gh_url = "https://github.com/simryang/pyinstaller_bootloader_w11"
        print(f"   # Upload {custom_wheel_name} to GitHub Release")
        release_url = (f"{gh_url}/releases/download/"
                       f"v{base_version}/{custom_wheel_name}")
        print(f"   pip install {release_url}")

        print("\n3. Direct from GitHub:")
        print(f"   pip install git+{gh_url}.git")

        print("\n4. In requirements.txt:")
        print(f"   PyInstaller @ {release_url}")

        # GitHub release command
        print("\n" + "=" * 70)
        print("[GitHub CLI Command]")
        print("=" * 70)
        print(f"\n   cd {repo_root}")
        print(f"   gh release create v{base_version} \\")
        print("       --repo simryang/pyinstaller_bootloader_w11 \\")
        title = f"PyInstaller {base_version} Custom Bootloader"
        print(f"       --title \"{title}\" \\")
        notes = (f"Custom bootloader for {system_info['os_version']} "
                 f"(Python {system_info['python_version']})")
        print(f"       --notes \"{notes}\" \\")
        print(f"       {final_wheel.name}")

        print("\n" + "=" * 70)

        return True

    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Wheel build failed: {e}")
        if hasattr(e, 'stderr') and e.stderr:
            print(f"\nError output:\n{e.stderr}")
        print("\nRequired packages:")
        print("  pip install build wheel")
        return False
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Restore original
        if init_backup.exists():
            shutil.move(str(init_backup), str(init_file))
            print("\n[OK] Version restored")


if __name__ == "__main__":
    success = build_custom_wheel()
    sys.exit(0 if success else 1)
