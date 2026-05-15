"""
expression_analyzer.py - 표정 분석 모듈
DeepFace 라이브러리를 사용하여 얼굴의 감정을 분류합니다.
"""

from dataclasses import dataclass
from typing import List, Optional

from deepface import DeepFace

from face_detector import FaceRegion
from config import DEEPFACE_ENFORCE_DETECTION, DEEPFACE_DETECTOR_BACKEND


@dataclass
class EmotionResult:
    """표정 분석 결과를 나타내는 데이터 클래스"""
    emotion: str            # 감정 레이블 (happy, sad, angry, surprised, neutral, fear, disgust)
    confidence: float       # 신뢰도 (0.0 ~ 1.0)
    region: FaceRegion      # 해당 얼굴 영역


class ExpressionAnalyzer:
    """DeepFace 기반 표정 분석 클래스"""

    # 지원하는 감정 목록
    EMOTIONS = ["happy", "sad", "angry", "surprise", "neutral", "fear", "disgust"]

    def __init__(self):
        """표정 분석기를 초기화합니다."""
        self._initialized = False
        print("[INFO] 표정 분석기 초기화 중...")

    def _ensure_initialized(self, frame):
        """
        최초 실행 시 모델을 로드합니다 (Lazy initialization).
        첫 분석 호출 시 모델이 다운로드/로드됩니다.
        """
        if not self._initialized:
            try:
                # 워밍업 분석 (모델 로드 트리거)
                DeepFace.analyze(
                    img_path=frame,
                    actions=["emotion"],
                    enforce_detection=DEEPFACE_ENFORCE_DETECTION,
                    detector_backend=DEEPFACE_DETECTOR_BACKEND,
                    silent=True,
                )
                self._initialized = True
                print("[INFO] 표정 분석 모델 로드 완료")
            except Exception as e:
                print(f"[WARNING] 모델 초기화 중 오류 (계속 시도합니다): {e}")
                self._initialized = True  # 반복 시도 방지

    def analyze(self, frame, face_regions: List[FaceRegion]) -> List[EmotionResult]:
        """
        감지된 얼굴들의 표정을 분석합니다.

        Args:
            frame: OpenCV BGR 이미지 (numpy array)
            face_regions: 감지된 얼굴 영역 리스트

        Returns:
            표정 분석 결과 리스트
        """
        self._ensure_initialized(frame)

        results = []

        for region in face_regions:
            emotion_result = self._analyze_single_face(frame, region)
            if emotion_result is not None:
                results.append(emotion_result)

        return results

    def _analyze_single_face(self, frame, region: FaceRegion) -> Optional[EmotionResult]:
        """
        단일 얼굴에 대해 표정을 분석합니다.

        Args:
            frame: 전체 프레임
            region: 분석할 얼굴 영역

        Returns:
            EmotionResult 또는 분석 실패 시 None
        """
        try:
            # 얼굴 영역 잘라내기 (여유 공간 포함)
            padding = 20
            y_start = max(0, region.y - padding)
            y_end = min(frame.shape[0], region.y + region.h + padding)
            x_start = max(0, region.x - padding)
            x_end = min(frame.shape[1], region.x + region.w + padding)

            face_img = frame[y_start:y_end, x_start:x_end]

            # 얼굴 이미지가 너무 작으면 건너뜀
            if face_img.shape[0] < 10 or face_img.shape[1] < 10:
                return None

            # DeepFace 분석
            analysis = DeepFace.analyze(
                img_path=face_img,
                actions=["emotion"],
                enforce_detection=DEEPFACE_ENFORCE_DETECTION,
                detector_backend=DEEPFACE_DETECTOR_BACKEND,
                silent=True,
            )

            # 결과 파싱 (DeepFace는 리스트 또는 딕셔너리를 반환)
            if isinstance(analysis, list):
                analysis = analysis[0]

            dominant_emotion = analysis.get("dominant_emotion", "unknown")
            emotion_scores = analysis.get("emotion", {})
            confidence = emotion_scores.get(dominant_emotion, 0.0) / 100.0

            return EmotionResult(
                emotion=dominant_emotion,
                confidence=confidence,
                region=region,
            )

        except Exception:
            # 분석 실패 시 None 반환 (프로그램은 계속 동작)
            return None
