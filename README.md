# PyInstaller - Custom Bootloader for Windows 11

[![Build Status](https://github.com/simryang/pyinstaller_bootloader_w11/actions/workflows/build-bootloader.yml/badge.svg)](https://github.com/simryang/pyinstaller_bootloader_w11/actions)

이 저장소는 커스텀 bootloader가 포함된 PyInstaller wheel 패키지를 제공합니다.

## 특징

- ✅ **Windows 11 최적화**: Windows 11 환경에서 빌드된 bootloader
- ✅ **Visual Studio 빌드**: 정적 링킹으로 모든 Python 버전 호환
- ✅ **상세한 버전 정보**: 파일명에 OS, Python 버전 포함
- ✅ **자동 빌드**: GitHub Actions를 통한 자동 빌드 및 릴리스

## 파일명 형식

```
PyInstaller-{version}+bootloader.{os}.{python_version}-py3-none-any.whl
```

예시:
- `PyInstaller-6.7.0+bootloader.win11.py311-py3-none-any.whl`
- `PyInstaller-6.7.0+bootloader.win11.py39-py3-none-any.whl`

## 설치 방법

### 1. GitHub Release에서 직접 설치

```bash
# Python 3.11용
pip install https://github.com/simryang/pyinstaller_bootloader_w11/releases/download/v6.7.0/PyInstaller-6.7.0+bootloader.win11.py311-py3-none-any.whl

# Python 3.9용
pip install https://github.com/simryang/pyinstaller_bootloader_w11/releases/download/v6.7.0/PyInstaller-6.7.0+bootloader.win11.py39-py3-none-any.whl
```

### 2. requirements.txt에 추가

```txt
# requirements.txt
PyInstaller @ https://github.com/simryang/pyinstaller_bootloader_w11/releases/download/v6.7.0/PyInstaller-6.7.0+bootloader.win11.py311-py3-none-any.whl
```

### 3. Git 저장소에서 직접 설치

```bash
pip install git+https://github.com/simryang/pyinstaller_bootloader_w11.git
```

## 로컬 빌드

### 필수 요구사항

- Python 3.9 이상
- Visual Studio 2015 이상 (또는 Build Tools)
- Git

### 빌드 절차

```bash
# 1. 저장소 클론
git clone https://github.com/simryang/pyinstaller_bootloader_w11.git
cd pyinstaller_bootloader_w11

# 2. 빌드 의존성 설치
pip install build wheel

# 3. Bootloader 빌드
cd bootloader
python waf all
cd ..

# 4. Wheel 패키지 빌드
python build_wheel_with_bootloader.py
```

빌드 결과물은 `dist/` 디렉토리에 생성됩니다.

## GitHub Release 생성

### GitHub CLI 사용 (권장)

```bash
# gh CLI 설치 필요: https://cli.github.com/

# Release 생성 및 wheel 업로드
gh release create v6.7.0 \
    --repo simryang/pyinstaller_bootloader_w11 \
    --title "PyInstaller 6.7.0 with Custom Bootloader" \
    --notes "Custom bootloader for Windows 11" \
    dist/*.whl
```

### 웹 UI 사용

1. GitHub 저장소 페이지로 이동
2. **Releases** → **Create a new release**
3. Tag 입력: `v6.7.0`
4. Title 입력: `PyInstaller 6.7.0 with Custom Bootloader`
5. `dist/` 폴더의 `.whl` 파일 드래그 앤 드롭
6. **Publish release** 클릭

## GitHub Actions 자동 빌드

### 수동 실행

1. GitHub 저장소의 **Actions** 탭 이동
2. **Build Custom Bootloader Wheel** 워크플로우 선택
3. **Run workflow** 클릭
4. 옵션 선택 후 실행

### 태그 푸시로 자동 실행

```bash
# 태그 생성 및 푸시
git tag v6.7.0
git push origin v6.7.0

# 자동으로 빌드 시작 및 Release 생성
```

## 여러 Python 환경에 배포

로컬 Python 환경에 한 번 빌드한 bootloader를 배포하려면:

```bash
python deploy_bootloader.py
```

이 스크립트는 다음 경로에 bootloader를 복사합니다:
- Poetry 가상환경
- 전역 Python 설치

## 버전 정보 확인

```bash
# Wheel에서 버전 확인
pip show pyinstaller

# Bootloader 정보 확인
python -c "from PyInstaller import __version__; print(__version__)"
```

## 문제 해결

### Bootloader 빌드 실패

```bash
# Visual Studio Build Tools 설치 확인
where cl

# 수동으로 환경 변수 설정
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat"
```

### Wheel 빌드 실패

```bash
# 필수 패키지 설치
pip install --upgrade build wheel setuptools

# 캐시 정리 후 재시도
python -m build --wheel --no-isolation
```

## 라이선스

PyInstaller는 GNU General Public License v2.0 라이선스를 따르며, bootloader에 대한 예외 조항이 있습니다.

자세한 내용은 [COPYING.txt](COPYING.txt)를 참조하세요.

## 관련 링크

- [공식 PyInstaller](https://github.com/pyinstaller/pyinstaller)
- [PyInstaller 문서](https://pyinstaller.org/)
- [Bootloader 빌드 가이드](https://pyinstaller.readthedocs.io/en/latest/bootloader-building.html)

## 기여

이슈나 PR은 언제든지 환영합니다!

---

**Note**: 이 저장소는 커스텀 bootloader가 포함된 PyInstaller 배포판입니다. 공식 PyInstaller와 동일한 기능을 제공하지만, Windows 11 환경에서 빌드된 최적화된 bootloader를 포함합니다.
