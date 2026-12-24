# whisper-personal-adapter
whisper와 번역 모델을 위한 데이터셋 관리 및 파인튜닝 도구

## Feature
- **whisper 파인튜닝**
    - 유튜브 영상 추출
    - audio2text 형태의 데이터셋
    - 배경음악 제거 및 VAD 전처리
    - jsonl 형식으로 데이터 관리
- 번역 모델 파인튜닝
    - text2text 형태의 데이터셋(원문-번역문)
    - jsonl 형식으로 데이터 관리


## Installation

```powershell
pip install "git+https://github.com/leejunsu0530/whisper-personal-adapter"
```

## Usage

```python
import mediatune

```