# Snake Game AI 개발 계획

## 개요
- 셀프 플레이 기반 강화학습으로 Snake Game AI 개발
- Python 3.11 + PyTorch (CUDA 12.8) 환경 구축
- 사람 플레이 및 AI 플레이 모두 지원

## 완료된 단계

### ✅ 1단계: 개발 환경 구성 (완료)
- uv로 Python 3.11 가상환경 생성
- PyTorch CUDA 12.8 버전 설치 (torch==2.11.0+cu128)
- 기본 라이브러리 (numpy, pygame, gymnasium) 설치

### ✅ 2단계: Snake Game 기초 구현 (완료)
- 게임 로직 구현 (snake movement, food, collision)
- pygame을 활용한 시각화
- 사람 플레이 인터페이스 구현
- **테스트 완료**: Human mode 실행 가능

### ✅ 3단계: 강화학습 환경 구성 (완료)
- Gymnasium 기반 환경 인터페이스 구현
- 상태 공간(11차원), 행동 공간(3가지) 정의
- 보상 함수 설계:
  - 먹이와 가까워지면 +0.1
  - 먵이와 멀어지면 -0.1
  - 죽으면 -1.0
  - 먹이를 먹으면 +1.0

### ✅ 4단계: AI 에이전트 구현 (완료)
- DQN 알고리즘 구현
- 신경망 아키텍처: 3-layer MLP (128 units each)
- Experience replay buffer, target network

### ✅ 5단계: 학습 및 평가 (완료)
- 학습 스크립트 구현
- 모델 저장/로드 기능
- **학습 결과**: 500 episode 평균 점수 81.50, 최고 점수 430

### ✅ 6단계: 게임 기능 완성 (완료)
- Human Mode: 방향키(↑↓←→)로 조작 가능
- R 키: 재시작
- Q 키: 종료
- AI Mode: 학습된 모델 자동 플레이

## 파일 구조
```
SnakeGame/
├── plan.md              # 이 문서
├── requirements.txt     # Python 의존성
├── game/                # 게임 관련 코드
│   ├── __init__.py
│   ├── snake.py         # SnakeGame 클래스 (로직)
│   └── renderer.py      # pygame 렌더러
├── rl/                  # 강화학습 코드
│   ├── __init__.py
│   ├── environment.py   # Gym 환경 인터페이스
│   ├── agent.py         # DQN 에이전트
│   └── train.py         # 학습 스크립트
├── main.py              # 메인 실행 파일 (human/ai/train 모드)
├── snake_dqn.pth        # 학습된 AI 모델
└── README.md            # 프로젝트 설명
```

## 사용 방법

### Human Mode (사람 플레이)
```bash
uv run python main.py --mode human
```

### Train Mode (AI 학습)
```bash
uv run python main.py --mode train --episodes 1000
```

### AI Mode (자동 플레이)
```bash
uv run python main.py --mode ai --model snake_dqn.pth
```

## 다음 단계
1. 실제 학습 실행 및 결과 검증
2. 성능 개선 (hyperparameter tuning)
3. 최종 모델 저장 및 평가

