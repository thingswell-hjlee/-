"""
display.py - 화면 표시 모듈
바운딩 박스와 감정 레이블을 영상 위에 오버레이하여 표시합니다.
"""

import cv2
from typing import List

from face_detector import FaceRegion
from expression_analyzer import EmotionResult
from config import (
    WINDOW_NAME,
    BBOX_COLOR,
    BBOX_THICKNESS,
    TEXT_COLOR,
    TEXT_FONT_SCALE,
    TEXT_THICKNESS,
    TEXT_OFFSET_Y,
    QUIT_KEY,
)


class Display:
    """OpenCV 윈도우를 통한 영상 표시 클래스"""

    def __init__(self):
        """디스플레이를 초기화합니다."""
        self.window_name = WINDOW_NAME

    def render(self, frame, emotion_results: List[EmotionResult]):
        """
        프레임에 분석 결과를 오버레이하여 표시합니다.

        Args:
            frame: OpenCV BGR 이미지
            emotion_results: 표정 분석 결과 리스트
        """
        # 각 결과에 대해 바운딩 박스와 텍스트 표시
        for result in emotion_results:
            self._draw_face_box(frame, result.region)
            self._draw_emotion_label(frame, result)

        # 윈도우에 표시
        cv2.imshow(self.window_name, frame)

    def render_frame_only(self, frame):
        """
        분석 결과 없이 프레임만 표시합니다.

        Args:
            frame: OpenCV BGR 이미지
        """
        cv2.imshow(self.window_name, frame)

    def check_quit(self) -> bool:
        """
        종료 키 입력을 확인합니다.

        Returns:
            종료 키가 눌렸으면 True
        """
        key = cv2.waitKey(1) & 0xFF
        return key == QUIT_KEY

    def close(self):
        """모든 OpenCV 윈도우를 닫습니다."""
        cv2.destroyAllWindows()
        print("[INFO] 디스플레이 종료")

    def _draw_face_box(self, frame, region: FaceRegion):
        """얼굴 영역에 바운딩 박스를 그립니다."""
        cv2.rectangle(
            frame,
            (region.x, region.y),
            (region.x + region.w, region.y + region.h),
            BBOX_COLOR,
            BBOX_THICKNESS,
        )

    def _draw_emotion_label(self, frame, result: EmotionResult):
        """바운딩 박스 위에 감정 레이블을 표시합니다."""
        label = f"{result.emotion} ({result.confidence:.0%})"

        # 텍스트 위치 (바운딩 박스 좌상단 위)
        text_x = result.region.x
        text_y = result.region.y + TEXT_OFFSET_Y

        # 텍스트 배경 (가독성 향상)
        (text_w, text_h), _ = cv2.getTextSize(
            label, cv2.FONT_HERSHEY_SIMPLEX, TEXT_FONT_SCALE, TEXT_THICKNESS
        )
        cv2.rectangle(
            frame,
            (text_x, text_y - text_h - 5),
            (text_x + text_w, text_y + 5),
            (0, 0, 0),
            -1,  # 채우기
        )

        # 텍스트 표시
        cv2.putText(
            frame,
            label,
            (text_x, text_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            TEXT_FONT_SCALE,
            TEXT_COLOR,
            TEXT_THICKNESS,
        )
