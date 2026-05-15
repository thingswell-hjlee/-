"""
camera.py - 카메라 캡처 모듈
노트북 내장 카메라 또는 USB 웹캠으로부터 영상을 캡처합니다.
"""

import cv2
from config import CAMERA_DEVICE_ID, DISPLAY_WIDTH, DISPLAY_HEIGHT


class Camera:
    """카메라 초기화, 프레임 캡처, 리소스 해제를 관리하는 클래스"""

    def __init__(self, device_id: int = CAMERA_DEVICE_ID):
        """
        카메라를 초기화합니다.

        Args:
            device_id: 카메라 장치 번호 (기본값: 0)
        """
        self.device_id = device_id
        self.cap = None

    def open(self) -> bool:
        """
        카메라를 엽니다.

        Returns:
            성공 여부 (True/False)
        """
        self.cap = cv2.VideoCapture(self.device_id)

        if not self.cap.isOpened():
            print(f"[ERROR] 카메라를 열 수 없습니다. (Device ID: {self.device_id})")
            return False

        # 해상도 설정
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, DISPLAY_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, DISPLAY_HEIGHT)

        print(f"[INFO] 카메라 초기화 완료 (Device: {self.device_id})")
        return True

    def read_frame(self):
        """
        카메라에서 한 프레임을 읽습니다.

        Returns:
            (success, frame) 튜플. 실패 시 (False, None)
        """
        if self.cap is None or not self.cap.isOpened():
            return False, None

        ret, frame = self.cap.read()
        return ret, frame

    def release(self):
        """카메라 리소스를 해제합니다."""
        if self.cap is not None:
            self.cap.release()
            print("[INFO] 카메라 리소스 해제 완료")

    def __enter__(self):
        """Context manager 진입"""
        self.open()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager 종료"""
        self.release()
        return False
