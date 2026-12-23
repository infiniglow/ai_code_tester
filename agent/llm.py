from os import getenv

from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    OpenAI
)

load_dotenv()

YANDEX_FOLDER_ID = getenv("YC_FOLDER_ID")
YANDEX_API_KEY = getenv("YC_API_KEY")

MODEL = f"gpt://{YANDEX_FOLDER_ID}/deepseek-v4.1-flash/latest"

client = None


def create_client():
    if not YANDEX_FOLDER_ID:
        raise RuntimeError("YC_FOLDER_ID не найден!")

    if not YANDEX_API_KEY:
        raise RuntimeError("YC_API_KEY не найден!")

    return OpenAI(
        api_key=YANDEX_API_KEY,
        project=YANDEX_FOLDER_ID,
        base_url="https://ai.api.cloud.yandex.net/v1",
        timeout=180.0,
        max_retries=1
    )


def send_request(prompt):
    global client

    if client is None:
        client = create_client()

    try:
        response = client.responses.create(
            model=MODEL,
            input=prompt
        )
    except APITimeoutError as error:
        raise RuntimeError(
            "Превышено время ожидания ответа от Yandex AI API!"
        ) from error
    except APIConnectionError as error:
        raise RuntimeError(
            "Ошибка соединения с Yandex AI API!"
        ) from error
    except APIStatusError as error:
        raise RuntimeError(
            f"Ошибка Yandex AI API (HTTP {error.status_code})!"
        ) from error
    except APIError as error:
        raise RuntimeError(
            "Ошибка при обращении к Yandex AI API!"
        ) from error

    text = response.output_text

    if not text or not text.strip():
        raise RuntimeError("Yandex AI API вернул пустой ответ!")

    return text.strip()
