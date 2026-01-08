#!/usr/bin/env python3
"""
PyInstaller Bootloader 배포 스크립트
한 번 빌드한 bootloader를 여러 Python 환경에 배포합니다.
"""
import os
import shutil
from pathlib import Path

# 빌드된 bootloader 소스 경로
BOOTLOADER_SOURCE = Path(__file__).parent / "PyInstaller" / "bootloader" / "Windows-64bit-intel"

# 배포 대상 경로들
TARGET_PATHS = [
    r"D:\user\util\installed\poetry\virtualenvs\wiznet-s2e-tool-gui-oL4NZRjW-py3.11\Lib\site-packages\PyInstaller\bootloader\Windows-64bit-intel",
    r"D:\user\util\installed\python3.11\Lib\site-packages\PyInstaller\bootloader\Windows-64bit-intel",
    r"D:\user\util\installed\python3.9\Lib\site-packages\PyInstaller\bootloader\Windows-64bit-intel",
]

# 복사할 파일들
BOOTLOADER_FILES = [
    "run.exe",
    "run_d.exe",
    "runw.exe",
    "runw_d.exe",
]


def deploy_bootloader():
    """빌드된 bootloader를 대상 경로들에 복사"""
    if not BOOTLOADER_SOURCE.exists():
        print(f"❌ Bootloader 소스 경로를 찾을 수 없습니다: {BOOTLOADER_SOURCE}")
        return False

    print(f"📦 Bootloader 소스: {BOOTLOADER_SOURCE}\n")

    success_count = 0
    for target_path_str in TARGET_PATHS:
        target_path = Path(target_path_str)

        print(f"🔄 배포 중: {target_path}")

        # 대상 경로 존재 확인
        if not target_path.exists():
            print(f"   ⚠️  경로가 존재하지 않습니다. 건너뜁니다.\n")
            continue

        # 파일 복사
        copied = 0
        for filename in BOOTLOADER_FILES:
            source_file = BOOTLOADER_SOURCE / filename
            target_file = target_path / filename

            if not source_file.exists():
                print(f"   ⚠️  소스 파일 없음: {filename}")
                continue

            try:
                # 백업 (선택적)
                if target_file.exists():
                    backup_file = target_file.with_suffix(target_file.suffix + ".bak")
                    shutil.copy2(target_file, backup_file)
                    print(f"   💾 백업: {filename}.bak")

                # 복사
                shutil.copy2(source_file, target_file)
                copied += 1
                print(f"   ✅ 복사 완료: {filename}")
            except Exception as e:
                print(f"   ❌ 복사 실패 ({filename}): {e}")

        if copied > 0:
            print(f"   📊 {copied}/{len(BOOTLOADER_FILES)} 파일 배포 완료\n")
            success_count += 1
        else:
            print(f"   ❌ 배포 실패\n")

    print(f"\n{'='*60}")
    print(f"✨ 배포 완료: {success_count}/{len(TARGET_PATHS)} 경로")
    print(f"{'='*60}")

    return success_count > 0


if __name__ == "__main__":
    deploy_bootloader()
