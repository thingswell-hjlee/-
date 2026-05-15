# Setup Guide - Face Expression AI Test

## 1. 사전 요구사항

### 하드웨어
- 노트북 내장 카메라 또는 USB 웹캠
- CPU: Intel i5 / AMD Ryzen 5 이상 권장 (GPU 없이도 동작)
- RAM: 4GB 이상 (8GB 권장)

### 소프트웨어
- Python 3.8 이상 (3.10 권장)
- pip (Python 패키지 관리자)
- Git (선택사항, 소스 코드 다운로드용)

### OS별 추가 요구사항

| OS | 추가 사항 |
|----|-----------|
| Windows | Visual C++ Redistributable 설치 필요할 수 있음 |
| macOS | 카메라 접근 권한 허용 (시스템 환경설정 > 보안) |
| Linux | `libgl1-mesa-glx`, `libglib2.0-0` 패키지 필요 |

---

## 2. 설치 방법

### Step 1: 프로젝트 다운로드

```bash
git clone https://github.com/thingswell-hjlee/face-expression-ai-test.git
cd face-expression-ai-test
```

또는 ZIP 다운로드 후 압축 해제:
```bash
cd face-expression-ai-test
```

### Step 2: 가상환경 생성 (권장)

```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate
```

### Step 3: 패키지 설치

```bash
pip install -r requirements.txt
```

#### requirements.txt 내용:
```
opencv-python>=4.8.0
deepface>=0.0.89
tf-keras>=2.15.0
numpy>=1.24.0
```

> **참고**: 최초 설치 시 TensorFlow가 함께 설치되며 약 500MB~1GB의 디스크 공간이 필요합니다.

### Step 4: 모델 사전 다운로드 (선택사항)

DeepFace는 최초 실행 시 감정 분석 모델을 자동으로 다운로드합니다.  
인터넷 없는 환경에서 사용하려면 미리 다운로드하세요:

```bash
python -c "from deepface import DeepFace; DeepFace.analyze(img_path='test.jpg', actions=['emotion'], enforce_detection=False)"
```

> 이미 한 번 실행했다면 모델이 `~/.deepface/weights/` 에 캐시됩니다.

---

## 3. 실행 방법

### 기본 실행

```bash
python main.py
```

### 실행 후 동작
1. 카메라 윈도우가 열립니다.
2. 얼굴이 감지되면 바운딩 박스와 감정 레이블이 표시됩니다.
3. 콘솔에 실시간 감정 분석 결과가 출력됩니다.
4. **`q` 키를 누르면 프로그램이 종료됩니다.**

### 실행 예시 (콘솔 출력)

```
[INFO] 카메라 초기화 완료 (Device: 0)
[INFO] 표정 분석 모델 로드 완료
[2026-05-15 14:30:01] Detected emotion: happy (confidence: 0.92)
[2026-05-15 14:30:02] Detected emotion: neutral (confidence: 0.87)
[2026-05-15 14:30:03] Detected emotion: surprised (confidence: 0.78)
[INFO] 프로그램을 종료합니다.
```

---

## 4. 문제 해결 (Troubleshooting)

### 카메라가 열리지 않는 경우

**증상**: `[ERROR] 카메라를 열 수 없습니다.` 메시지 출력

**해결 방법**:
1. 다른 프로그램(Zoom, Teams 등)이 카메라를 사용 중인지 확인
2. 카메라 장치 ID 변경 시도:
   ```python
   # config.py에서 수정
   CAMERA_DEVICE_ID = 1  # 0 대신 1 시도
   ```
3. macOS: 시스템 환경설정 > 보안 및 개인 정보 보호 > 카메라 접근 허용
4. Linux: 카메라 권한 확인
   ```bash
   ls -la /dev/video*
   sudo usermod -aG video $USER
   ```

### TensorFlow 관련 오류

**증상**: `ImportError: No module named 'tensorflow'`

**해결 방법**:
```bash
pip install tensorflow>=2.15.0
```

**증상**: GPU 관련 경고 메시지 (동작에는 문제 없음)
```
Could not load dynamic library 'libcudart.so.11.0'
```
→ GPU가 없는 환경에서는 정상입니다. CPU로 동작합니다.

### DeepFace 모델 다운로드 실패

**증상**: 모델 다운로드 중 타임아웃

**해결 방법**:
1. 인터넷 연결 확인
2. 수동 다운로드 후 `~/.deepface/weights/` 폴더에 배치
3. 프록시 환경인 경우:
   ```bash
   export HTTPS_PROXY=http://your-proxy:port
   ```

### OpenCV 윈도우가 표시되지 않는 경우 (Linux)

```bash
# 필요한 라이브러리 설치
sudo apt-get install libgl1-mesa-glx libglib2.0-0
sudo apt-get install python3-tk
```

### 프레임 속도가 너무 느린 경우

`config.py`에서 분석 주기를 조절합니다:
```python
ANALYZE_EVERY_N_FRAMES = 5  # 기본값: 3 → 5로 증가
```

---

## 5. 설정 커스터마이징

`config.py` 파일에서 다음 값을 조정할 수 있습니다:

| 설정 | 기본값 | 설명 |
|------|--------|------|
| `CAMERA_DEVICE_ID` | `0` | 카메라 장치 번호 |
| `WINDOW_NAME` | `"Face Expression AI"` | 표시 윈도우 제목 |
| `ANALYZE_EVERY_N_FRAMES` | `3` | N프레임마다 분석 수행 |
| `DISPLAY_WIDTH` | `640` | 표시 영상 너비 |
| `DISPLAY_HEIGHT` | `480` | 표시 영상 높이 |
| `QUIT_KEY` | `ord('q')` | 종료 키 |

---

## 6. 제거 방법

```bash
# 가상환경 비활성화
deactivate

# 프로젝트 폴더 삭제
rm -rf face-expression-ai-test

# DeepFace 모델 캐시 삭제 (선택)
rm -rf ~/.deepface
```
