# Architecture - Face Expression AI Test

## 1. 시스템 아키텍처 개요

```
┌─────────────────────────────────────────────────────────┐
│                    Local PC (오프라인)                     │
│                                                         │
│  ┌──────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  Camera  │───▶│  Main Loop   │───▶│   Display    │  │
│  │ (OpenCV) │    │  Controller  │    │   (OpenCV)   │  │
│  └──────────┘    └──────┬───────┘    └──────────────┘  │
│                         │                               │
│                         ▼                               │
│                  ┌──────────────┐                       │
│                  │ Face Detect  │                       │
│                  │  (OpenCV)    │                       │
│                  └──────┬───────┘                       │
│                         │                               │
│                         ▼                               │
│                  ┌──────────────┐    ┌──────────────┐  │
│                  │  Expression  │───▶│   Console    │  │
│                  │  (DeepFace)  │    │   Logger     │  │
│                  └──────────────┘    └──────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## 2. 모듈 구성

### 2.1 파일 구조

```
face-expression-ai-test/
├── main.py                 # 엔트리포인트 및 메인 루프
├── camera.py               # 카메라 캡처 모듈
├── face_detector.py        # 얼굴 감지 모듈
├── expression_analyzer.py  # 표정 분석 모듈
├── display.py              # 화면 표시 모듈
├── logger.py               # 콘솔 로거 모듈
├── config.py               # 설정 값 관리
├── requirements.txt        # Python 패키지 의존성
├── requirements.md         # 요구사항 문서
├── architecture.md         # 아키텍처 문서
├── task-list.md            # 작업 목록
└── setup-guide.md          # 설치 가이드
```

### 2.2 모듈 역할

| 모듈 | 역할 | 주요 클래스/함수 |
|------|------|------------------|
| `main.py` | 프로그램 진입점, 메인 루프 관리 | `main()` |
| `camera.py` | 카메라 초기화, 프레임 캡처, 리소스 해제 | `Camera` 클래스 |
| `face_detector.py` | 프레임에서 얼굴 영역 감지 | `FaceDetector` 클래스 |
| `expression_analyzer.py` | 감지된 얼굴의 표정 분류 | `ExpressionAnalyzer` 클래스 |
| `display.py` | 바운딩 박스, 텍스트 오버레이, 윈도우 표시 | `Display` 클래스 |
| `logger.py` | 콘솔에 감정 결과 출력 | `log_emotion()` |
| `config.py` | 설정 상수 정의 | 상수 변수들 |

## 3. 데이터 흐름

```
1. Camera.read_frame()
   │
   ▼
2. FaceDetector.detect(frame)
   │  → List[FaceRegion(x, y, w, h)]
   ▼
3. ExpressionAnalyzer.analyze(frame, face_regions)
   │  → List[EmotionResult(emotion, confidence, region)]
   ▼
4. Display.render(frame, emotion_results)
   │  → 화면에 바운딩 박스 + 감정 레이블 표시
   ▼
5. Logger.log_emotion(emotion_results)
   │  → 콘솔에 타임스탬프 + 감정 출력
   ▼
6. 'q' 키 확인 → 종료 또는 1번으로 반복
```

## 4. 핵심 데이터 구조

```python
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class FaceRegion:
    """감지된 얼굴 영역"""
    x: int          # 좌상단 x 좌표
    y: int          # 좌상단 y 좌표
    w: int          # 너비
    h: int          # 높이

@dataclass
class EmotionResult:
    """표정 분석 결과"""
    emotion: str            # 감정 레이블 (happy, sad, angry, ...)
    confidence: float       # 신뢰도 (0.0 ~ 1.0)
    region: FaceRegion      # 해당 얼굴 영역
```

## 5. 주요 설계 결정

### 5.1 얼굴 감지 방식
- **1차 선택**: OpenCV Haar Cascade (`haarcascade_frontalface_default.xml`)
  - 장점: 빠른 속도, 추가 모델 다운로드 불필요
  - 단점: 정확도가 DNN 대비 낮음
- **대안**: OpenCV DNN 기반 얼굴 감지
  - DeepFace 내장 감지기 사용 가능

### 5.2 표정 분석 방식
- **DeepFace 라이브러리** 사용
  - 기본 모델: VGG-Face 기반 감정 분류기
  - `enforce_detection=False` 설정으로 감지 실패 시에도 크래시 방지
  - `detector_backend` 옵션으로 얼굴 감지 백엔드 선택 가능

### 5.3 성능 최적화 전략
- **프레임 스킵**: 매 N번째 프레임에서만 표정 분석 수행 (기본: 3프레임마다)
- **비동기 처리 고려**: 분석이 느릴 경우 별도 스레드에서 처리
- **해상도 조절**: 분석 시 얼굴 이미지를 적절한 크기로 리사이즈

### 5.4 보안 및 프라이버시
- 네트워크 소켓을 열지 않음
- 파일 I/O 없음 (모델 로드 제외)
- 메모리상에서만 프레임 처리 후 즉시 폐기

## 6. 에러 처리 전략

| 상황 | 처리 방식 |
|------|-----------|
| 카메라 열기 실패 | 에러 메시지 출력 후 종료 |
| 프레임 읽기 실패 | 재시도 3회 후 종료 |
| 얼굴 감지 실패 | 해당 프레임 건너뜀 (정상 동작 유지) |
| 표정 분석 실패 | "unknown" 표시 후 계속 진행 |
| 모델 로드 실패 | 에러 메시지 출력 후 종료 |

## 7. 의존성 관계

```
main.py
├── camera.py          (카메라 관리)
├── face_detector.py   (얼굴 감지)
│   └── OpenCV Haar/DNN
├── expression_analyzer.py  (표정 분석)
│   └── DeepFace + TensorFlow
├── display.py         (화면 출력)
│   └── OpenCV highgui
├── logger.py          (콘솔 출력)
└── config.py          (설정)
```
