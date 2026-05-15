"""
main.py - Face Expression AI Test
노트북 카메라를 통해 실시간으로 얼굴을 감지하고 표정을 분류합니다.

사용법:
    python main.py

종료:
    'q' 키를 누르면 프로그램이 종료됩니다.
"""

import sys

from camera import Camera
from face_detector import FaceDetector
from expression_analyzer import ExpressionAnalyzer
from display import Display
from logger import log_emotion
from config import ANALYZE_EVERY_N_FRAMES, MAX_RETRY_COUNT


def main():
    """메인 함수: 카메라 캡처 → 얼굴 감지 → 표정 분석 → 결과 표시 루프"""

    print("=" * 50)
    print("  Face Expression AI Test")
    print("  종료: 'q' 키를 누르세요")
    print("=" * 50)
    print()

    # === 모듈 초기화 ===
    camera = Camera()
    if not camera.open():
        print("[ERROR] 카메라를 열 수 없습니다. 프로그램을 종료합니다.")
        sys.exit(1)

    try:
        face_detector = FaceDetector()
    except RuntimeError as e:
        print(f"[ERROR] 얼굴 감지기 초기화 실패: {e}")
        camera.release()
        sys.exit(1)

    expression_analyzer = ExpressionAnalyzer()
    display = Display()

    # === 메인 루프 ===
    frame_count = 0
    retry_count = 0
    last_results = []  # 마지막 분석 결과 (프레임 스킵 시 사용)

    print("[INFO] 메인 루프 시작...")
    print()

    try:
        while True:
            # 1. 프레임 캡처
            success, frame = camera.read_frame()

            if not success:
                retry_count += 1
                if retry_count >= MAX_RETRY_COUNT:
                    print("[ERROR] 프레임 읽기 실패가 반복됩니다. 프로그램을 종료합니다.")
                    break
                continue

            retry_count = 0  # 성공 시 재시도 카운트 리셋
            frame_count += 1

            # 2. N프레임마다 표정 분석 수행 (성능 최적화)
            if frame_count % ANALYZE_EVERY_N_FRAMES == 0:
                # 얼굴 감지
                face_regions = face_detector.detect(frame)

                # 표정 분석 (얼굴이 감지된 경우만)
                if face_regions:
                    emotion_results = expression_analyzer.analyze(frame, face_regions)
                    if emotion_results:
                        last_results = emotion_results
                        # 콘솔 출력
                        log_emotion(emotion_results)
                else:
                    last_results = []

            # 3. 화면 표시 (매 프레임마다)
            if last_results:
                display.render(frame, last_results)
            else:
                display.render_frame_only(frame)

            # 4. 종료 키 확인
            if display.check_quit():
                print()
                print("[INFO] 'q' 키가 눌렸습니다.")
                break

    except KeyboardInterrupt:
        print()
        print("[INFO] Ctrl+C가 감지되었습니다.")

    finally:
        # === 리소스 정리 ===
        print("[INFO] 프로그램을 종료합니다...")
        camera.release()
        display.close()
        print("[INFO] 정상 종료되었습니다.")


if __name__ == "__main__":
    main()
