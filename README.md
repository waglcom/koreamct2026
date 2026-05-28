# Expense Claim Agent

이 프로젝트는 콘솔 기반 AI 에이전트 예제로, 경비 데이터 파일을 기반으로 경비 청구서 내용을 생성하고 Outlook(Microsoft Graph API)으로 메일을 발송합니다.

## 프로젝트 구조

```text
koreamct2026/
├─ labenv/                       # 로컬 Python 가상환경
│  ├─ Include/
│  ├─ Lib/
│  ├─ Scripts/
│  └─ pyvenv.cfg
├─ python/
│  ├─ .env                       # 로컬 환경변수 파일
│  ├─ agent-framework.py         # 메인 실행 스크립트
│  ├─ data.txt                   # 샘플 경비 데이터
│  └─ requirements.txt           # Python 의존성
└─ README.md
```

## 주요 기능

- data.txt 경비 데이터 로드
- 사용자 프롬프트와 함께 Agent Framework 실행
- 도구 함수 submit_claim 호출 시 실제 Outlook 메일 발송
- 메일 발송 경로: Microsoft Graph `sendMail`

## 사전 준비

1. Python 가상환경 활성화
2. 의존성 설치
3. Azure AD 앱 등록(App Registration) 및 Graph 권한 설정

### 1) 가상환경 활성화

```powershell
labenv\Scripts\Activate.ps1
```

### 2) 의존성 설치

```powershell
pip install -r .\python\requirements.txt
```

### 3) Microsoft Graph 권한 설정

Azure Portal > App registrations에서 앱을 생성하고 다음을 설정합니다.

- API permissions: `Microsoft Graph` -> `Mail.Send` (Application)
- Admin consent 승인
- Client secret 생성

또한 발신 메일박스(예: 공용 메일박스)가 실제로 발송 가능한 상태인지 확인합니다.

## 환경변수 설정

`python/.env` 파일에 아래 항목을 설정하세요.

```env
# Agent Framework
PROJECT_ENDPOINT=<your_azure_ai_project_endpoint>
MODEL_DEPLOYMENT_NAME=<your_model_deployment_name>

# Microsoft Graph Mail
GRAPH_TENANT_ID=<your_tenant_id>
GRAPH_CLIENT_ID=<your_app_client_id>
GRAPH_CLIENT_SECRET=<your_app_client_secret>
GRAPH_SENDER_ADDRESS=<shared_or_service_mailbox_address>
```

## 실행

```powershell
cd .\python
python .\agent-framework.py
```

## 테스트 체크리스트

- 환경변수 누락 시 명확한 오류 메시지가 출력되는지 확인
- 실행 후 `submit_claim` 호출 시 대상 메일함에 실제 메일이 수신되는지 확인
- 메일 제목/본문이 요청 내용(항목별 내역, 총액)을 반영하는지 확인

## 주의사항

- `GRAPH_CLIENT_SECRET`은 절대 저장소에 커밋하지 마세요.
- 운영 환경에서는 Key Vault 같은 비밀 관리 서비스를 권장합니다.
