"""
config.py - 설정 상수 정의
Face Expression AI Test 프로젝트의 전역 설정값을 관리합니다.
"""

# === 카메라 설정 ===
CAMERA_DEVICE_ID = 0            # 카메라 장치 번호 (0: 기본 내장 카메라)
DISPLAY_WIDTH = 640             # 표시 영상 너비 (픽셀)
DISPLAY_HEIGHT = 480            # 표시 영상 높이 (픽셀)

# === 표시 설정 ===
WINDOW_NAME = "Face Expression AI"  # OpenCV 윈도우 제목
QUIT_KEY = ord('q')                 # 종료 키 (기본: 'q')

# === 성능 설정 ===
ANALYZE_EVERY_N_FRAMES = 3     # N프레임마다 표정 분석 수행 (값이 클수록 CPU 부하 감소)
MAX_RETRY_COUNT = 3            # 프레임 읽기 실패 시 재시도 횟수

# === 얼굴 감지 설정 ===
FACE_DETECTION_SCALE_FACTOR = 1.3   # Haar Cascade 스케일 팩터
FACE_DETECTION_MIN_NEIGHBORS = 5    # Haar Cascade 최소 이웃 수
FACE_DETECTION_MIN_SIZE = (30, 30)  # 감지할 최소 얼굴 크기 (픽셀)

# === 표시 스타일 설정 ===
BBOX_COLOR = (0, 255, 0)       # 바운딩 박스 색상 (BGR: 초록색)
BBOX_THICKNESS = 2             # 바운딩 박스 두께
TEXT_COLOR = (0, 255, 0)       # 텍스트 색상 (BGR: 초록색)
TEXT_FONT_SCALE = 0.8          # 텍스트 크기
TEXT_THICKNESS = 2             # 텍스트 두께
TEXT_OFFSET_Y = -10            # 텍스트 Y축 오프셋 (바운딩 박스 위)

# === DeepFace 설정 ===
DEEPFACE_DETECTOR_BACKEND = "opencv"  # 얼굴 감지 백엔드
DEEPFACE_ENFORCE_DETECTION = False    # 얼굴 감지 실패 시 에러 방지
