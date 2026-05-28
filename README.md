# Expense Claim Agent (Python)

간단한 콘솔 기반 AI 에이전트 예제 프로젝트입니다.  
`data.txt`의 경비 데이터를 읽고, 사용자 요청을 받아 경비 청구서 이메일 내용을 생성한 뒤 도구 함수를 통해 발송 동작을 수행합니다.

## 프로젝트 구조

```text
koreamct2026/
├─ labenv/                       # 로컬 Python 가상환경
│  ├─ Include/
│  ├─ Lib/
│  ├─ Scripts/
│  └─ pyvenv.cfg
└─ python/                       # 실제 프로젝트 코드
   ├─ .env                       # 실행 환경변수 파일
   ├─ agent-framework.py         # 메인 실행 스크립트
   ├─ data.txt                   # 샘플 경비 데이터
   └─ requirements.txt           # 의존성 목록
```

## 동작 방식

1. `agent-framework.py` 실행 시 콘솔을 초기화합니다.
2. `data.txt`의 경비 데이터를 읽어 사용자에게 보여줍니다.
3. 사용자 입력을 받아 AI 에이전트에 전달합니다.
4. 에이전트가 경비 청구서 형식의 답변을 생성하고, `submit_claim` 도구를 호출해 이메일 발송 내용을 출력합니다.

## 사전 준비

- Windows PowerShell 기준
- Python 가상환경 `labenv` 사용
- Azure CLI 로그인 필요

```powershell
az login
```

## 설치

프로젝트 루트(`koreamct2026`) 기준:

```powershell
labenv\Scripts\Activate.ps1
pip install -r .\python\requirements.txt
```

## 환경변수 설정

`python/.env`에 아래 값을 설정합니다.

```env
PROJECT_ENDPOINT=<your_azure_ai_project_endpoint>
MODEL_DEPLOYMENT_NAME=<your_model_deployment_name>
```

실행 전에 PowerShell에서 환경변수를 로드하거나, 직접 세션 변수로 설정해서 사용합니다.

예시:

```powershell
$env:PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project-name>"
$env:MODEL_DEPLOYMENT_NAME="<deployment-name>"
```

## 실행

```powershell
cd .\python
python .\agent-framework.py
```

## 주요 의존성

- `agent-framework==1.0.0b260212`
- `azure-identity`
- `python-dotenv`
- `opentelemetry-semantic-conventions-ai==0.4.13`

## 참고

- 현재 `submit_claim`은 실제 메일 전송 대신 콘솔 출력으로 동작합니다.
- 스크립트에서 사용하는 데이터 파일 경로는 실행 파일 기준 상대 경로(`python/data.txt`)입니다.