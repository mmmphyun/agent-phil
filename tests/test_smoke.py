"""패키지 임포트 및 최소 CI 수집을 확인하는 스모크 테스트."""

from agent_phil import __version__


def test_package_version() -> None:
    assert __version__ == "0.1.0"
