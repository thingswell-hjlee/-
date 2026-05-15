"""
face_detector.py - 얼굴 감지 모듈
OpenCV Haar Cascade를 사용하여 프레임에서 얼굴 영역을 감지합니다.
"""

import cv2
from dataclasses import dataclass
from typing import List

from config import (
    FACE_DETECTION_SCALE_FACTOR,
    FACE_DETECTION_MIN_NEIGHBORS,
    FACE_DETECTION_MIN_SIZE,
)


@dataclass
class FaceRegion:
    """감지된 얼굴 영역을 나타내는 데이터 클래스"""
    x: int      # 좌상단 x 좌표
    y: int      # 좌상단 y 좌표
    w: int      # 너비
    h: int      # 높이


class FaceDetector:
    """Haar Cascade 기반 얼굴 감지 클래스"""

    def __init__(self):
        """Haar Cascade 분류기를 로드합니다."""
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

        if self.face_cascade.empty():
            raise RuntimeError("[ERROR] Haar Cascade 파일을 로드할 수 없습니다.")

        print("[INFO] 얼굴 감지기 초기화 완료")

    def detect(self, frame) -> List[FaceRegion]:
        """
        프레임에서 얼굴을 감지합니다.

        Args:
            frame: OpenCV BGR 이미지 (numpy array)

        Returns:
            감지된 얼굴 영역 리스트
        """
        # 그레이스케일 변환 (Haar Cascade 입력)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 얼굴 감지
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=FACE_DETECTION_SCALE_FACTOR,
            minNeighbors=FACE_DETECTION_MIN_NEIGHBORS,
            minSize=FACE_DETECTION_MIN_SIZE,
        )

        # FaceRegion 객체 리스트로 변환
        face_regions = []
        for (x, y, w, h) in faces:
            face_regions.append(FaceRegion(x=x, y=y, w=w, h=h))

        return face_regions
