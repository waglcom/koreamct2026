import os
import asyncio
from pathlib import Path

# 참조 추가
from agent_framework import tool, Agent
from agent_framework.azure import AzureOpenAIResponsesClient
from azure.identity import AzureCliCredential
from pydantic import Field
from typing import Annotated


async def main():
    # 콘솔을 지웁니다
    os.system('cls' if os.name=='nt' else 'clear')

    # expnses 데이터 파일을 로드합니다
    script_dir = Path(__file__).parent
    file_path = script_dir / 'data.txt'
    with file_path.open('r') as file:
        data = file.read() + "\n"

    # 프롬프트를 요청하세요
    user_prompt = input(f"파일에 있는 비용 데이터는 다음과 같습니다.:\n\n{data}\n\n어떻게 도와드리면 될까요?\n\n")
    
    # 비동기 에이전트 코드 실행
    await process_expenses_data (user_prompt, data)
    
async def process_expenses_data(prompt, expenses_data):

    # 도구와 지침을 사용하여 클라이언트를 생성하고 에이전트를 초기화합니다.
    credential = AzureCliCredential()
    async with (
        Agent(
            client=AzureOpenAIResponsesClient(
                credential=credential,
                deployment_name=os.getenv("MODEL_DEPLOYMENT_NAME"),
                project_endpoint=os.getenv("PROJECT_ENDPOINT"),
            ),
            instructions="""당신은 경비 청구서 제출을 위한 AI 도우미입니다.
                        사용자의 요청에 따라 경비 청구서를 생성하고 플러그인 기능을 사용하여 
                        expenses@contoso.com으로 '경비 청구서'라는 제목과 
                        항목별 경비 내역 및 총액을 포함하는 이메일을 발송합니다.
                        그런 다음 사용자에게 발송 완료를 알리는 확인 메시지를 보냅니다. 
                        사용자에게 추가 정보를 요구하지 말고, 
                        제공된 데이터만을 사용하여 이메일을 생성하세요.
                        항상 한국어로 대답하세요.""",
            tools=[submit_claim],
        ) as agent,
    ):    

        # 에이전트를 사용하여 경비 데이터를 처리합니다.
        try:
            # 제출할 메시지 목록에 입력 프롬프트를 추가합니다.
            prompt_messages = [f"{prompt}: {expenses_data}"]
            # 지정된 스레드에 대해 메시지와 함께 에이전트를 호출합니다.
            response = await agent.run(prompt_messages)
            # 응답을 표시합니다
            print(f"\n# Agent:\n{response}")
        except Exception as e:
            # 문제가 발생했습니다
            print (e)


# 이메일 기능을 위한 도구 함수를 생성합니다.
@tool(approval_mode="never_require")
def submit_claim(
    to: Annotated[str, Field(description="이메일을 받을 사람의 주소")],
    subject: Annotated[str, Field(description="이메일 제목")],
    body: Annotated[str, Field(description="이메일 본문 내용")]):
        print("\nTo:", to)
        print("Subject:", subject)
        print(body, "\n")


if __name__ == "__main__":
    asyncio.run(main())
