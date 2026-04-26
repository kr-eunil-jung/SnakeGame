**Qwen3-Coder-Next로 생성된 프로젝트입니다.**

# Snake Game AI

Python + PyTorch(CUDA 12.8) 기반의 스네이크 게임 및 강화학습 에이전트입니다.

## 개요

이 프로젝트는 다음을 포함합니다:
- **Snake Game**: 전통적인 스네이크 게임
- **Human Mode**: 키보드 조작으로 사람 플레이
- **AI Mode**: 강화학습(DQN)으로 학습된 에이전트 자동 플레이

## 설치

### 1. Python 환경 설정

```bash
# uv로 Python 3.11 가상환경 생성
uv venv --python 3.11 .venv

# 가상환경 활성화
# Windows:
.venv\Scripts\activate
```

### 2. 의존성 설치

```bash
# PyTorch with CUDA 12.8
uv pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128

# 게임 및 RL 라이브러리
uv pip install pygame gymnasium numpy
```

## 사용 방법

### Human Mode (사람 플레이)

```bash
uv run python main.py --mode human
```

**조작 방법**: 방향키(↑, ↓, ←, →) | 게임 오버 후 R: 재시작, Q: 종료

### Train Mode (AI 학습)

```bash
uv run python main.py --mode train --episodes 1000 --max-steps 500
```

**Train Mode 실행 파라미터**:
- `--episodes`: 학습 에피소드 수 (기본값: 1000)
- `--max-steps`: 에피소드당 최대 스텝 수 (기본값: 500, 0은 무제한)

### AI Mode (자동 플레이)

```bash
# 사전 학습된 모델 사용
uv run python main.py --mode ai

# 또는 특정 모델 파일 지정
uv run python main.py --mode ai --model path/to/model.pth
```

**AI Mode 실행 파라미터**:
- `--model`: 로드할 모델 파일 경로 (기본값: `snake_dqn.pth`)
- 게임 속도는 15 FPS로 고정됩니다
- 창을 닫거나 Ctrl+C로 종료할 수 있습니다

## 실행 파라미터 설명

전체 공통 파라미터:
- `--mode`: 게임 모드 (`human`, `ai`, `train`) - 필수 지정
- `--episodes`: 학습 에피소드 수 (default: 1000) - train mode 전용
- `--max-steps`: 에피소드당 최대 스텝 (default: 500, 0은 무제한) - train mode 전용

**AI Mode 실행 예시**:
```bash
# 기본 모델 사용
uv run python main.py --mode ai

# 커스텀 모델 파일 지정
uv run python main.py --mode ai --model rl/my_trained_model.pth
```

## 구조

```
SnakeGame/
├── game/              # 게임 로직 및 렌더링
│   ├── __init__.py
│   ├── snake.py       # SnakeGame 클래스 (게임 로직)
│   └── renderer.py    # pygame 렌더러 (human mode 전용)
├── rl/                # 강화학습 코드
│   ├── __init__.py
│   ├── environment.py # Gymnasium 환경 인터페이스
│   ├── agent.py       # DQN 에이전트
│   ├── train.py       # 학습 스크립트
│   └── snake_dqn.pth  # 사전 학습된 모델 파일
├── main.py            # 메인 실행 파일 (human/ai/train mode)
└── requirements.txt   # 의존성 목록
```

## 기술 스택

- **Python**: 3.11
- **Deep Learning**: PyTorch 2.11.0 + CUDA 12.8
- **Game Framework**: pygame 2.5+
- **RL Library**: Gymnasium

## AI Mode 동작 방식

- DQN 에이전트가 학습된 정책으로 게임을 자동 플레이합니다
- 상태(state): 뱀의 위치, 방향, 음식 위치 등 11개 특징
- 행동(action): 직진(0), 우회전(1), 좌회전(2)
- 프레임 제한: 먹이를 섭취하지 않고 500×뱀길이 프레임 이상 시 게임 종료

## 학습 알고리즘

DQN (Deep Q-Network)를 사용한 강화학습:
- 상태: 뱀의 위치, 방향, 음식 위치 등 11개 특징
- 행동: 직진, 우회전, 좌회전
- 보상: 음식 섭취 +10, 충돌 -10
- 메모리: Experience Replay (100,000 samples)
- 목표: 최대 점수 달성과 무한 루프 방지를 위한 프레임 제한

## 시스템 요구사항

- **Minimum**: Python 3.11, CPU
- **Recommended**: CUDA 12.8 지원 GPU (RTX 5070Ti 등)
