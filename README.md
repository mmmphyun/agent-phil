# agent-phil

블랙박스 에이전트 프레임워크를 배제하고 OS 실행 격리부터 보안 정책 게이트, 정량 평가 하네스까지 저수준 원리로 직접 구축하는 AI 에이전트 프로젝트입니다.

## 프로젝트 목표

- Python 3.11+ 표준 라이브러리, 순수 HTTP/SSE, JSON Schema, Linux 커널 시스템 콜만으로 에이전트 전 계층을 구현합니다.
- 4주 압축 트랙으로 격리 실행기, 원시 추론 루프, 상태·정책 통제, 관측성·평가 체계를 단계적으로 구축합니다.

## 4주 개발 로드맵

| 주차 | 핵심 주제 | 주요 구현 대상 |
| --- | --- | --- |
| 1주차 | OS 격리 샌드박스 | `cgroup v2`, 비특권 `namespaces`, `pivot_root`, `seccomp-bpf`, 논블로킹 파이프 상한 제어, `SandboxBackend` 추상화 분리 |
| 2주차 | 원시 에이전트 루프 | 순수 HTTP/SSE 스트리밍 클라이언트(공식 Gemini API 기본), ReAct 루프, 엄격한 JSON Schema 파서, 컨텍스트 압축기 |
| 3주차 | 상태, 정책 게이트, MCP, A2A | SQLite 체크포인트 저장소, 화이트리스트·승인 게이트·멱등키, SQLite FTS5 RAG 기반 JSON-RPC 2.0 MCP 서버, 최소 A2A 엔드포인트(`/.well-known/agent.json`, `tasks/send`) |
| 4주차 | 관측성, 평가 하네스, 클라우드 배포 | 단계별 구조화 트레이스 로거, 골든 시나리오 자동 평가 러너, 가드레일·지연시간 벤치마크, GCP Cloud Run + 최소 권한 IAM 배포(선택) |

- **샌드박스 백엔드 분리**: 로컬 WSL2·Linux에서는 `LinuxKernelSandbox`(`cgroup v2`·`pivot_root`·`seccomp`)를 실행합니다. Cloud Run(gVisor) 환경에서는 중첩 커널 네임스페이스 제약을 피하기 위해 `SubprocessBoundedSandbox` 어댑터로 전환합니다.

## 브랜치 및 커밋 규약

- **커밋 형식**: `<type>(<scope>): <한글 요약>` 형식으로 원자적 커밋을 작성합니다.
- **브랜치 전략**: 주차별 작업 브랜치(`week1/sandbox` - `week4/eval-bench`)에서 개발하고, 주차 완료 시 `main`으로 PR 1건을 병합합니다.
- **CI 정책**: GitHub Actions에서 `ruff` 정적 검사, 포맷 검사, 단위 테스트를 실행하며 CD와 상시 이슈 관리는 생략합니다.

## 로컬 검증 명령

```powershell
uv run ruff check .
uv run ruff format --check .
uv run pytest -v -m "not kernel_sandbox"
```

> [!NOTE]
> `kernel_sandbox` 마커가 붙은 커널 격리 통합 테스트는 Linux 커널 `cgroup v2`와 비특권 네임스페이스가 필요하므로, WSL2 Ubuntu의 ext4 가상환경(`UV_PROJECT_ENVIRONMENT="$HOME/.venvs/agent-phil"`)에서 실행합니다.
