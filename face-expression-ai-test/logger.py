"""
logger.py - 콘솔 로거 모듈
감정 분석 결과를 타임스탬프와 함께 콘솔에 출력합니다.
"""

from datetime import datetime
from typing import List

from expression_analyzer import EmotionResult


def log_emotion(results: List[EmotionResult]):
    """
    감정 분석 결과를 콘솔에 출력합니다.

    Args:
        results: 표정 분석 결과 리스트

    출력 형식:
        [2026-05-15 14:30:00] Detected emotion: happy (confidence: 92%)
    """
    if not results:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for result in results:
        print(
            f"[{timestamp}] Detected emotion: {result.emotion} "
            f"(confidence: {result.confidence:.0%})"
        )
