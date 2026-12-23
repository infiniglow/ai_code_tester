from pathlib import Path

import streamlit as st

from agent.pipeline import check_dependencies, run_pipeline


def main():
    st.title("ИИ-агент для тестирования Python-кода")

    st.warning(
        "Используйте только доверенный исходный код. "
        "Тестирование выполняется в локальном окружении "
        "без полной изоляции."
    )

    missing = check_dependencies()

    if missing:
        st.error("Отсутствуют необходимые библиотеки:")

        for package in missing:
            st.write(f"- {package}")

        st.write("Установите зависимости командой:")
        st.code("python -m pip install -r requirements.txt")
        return

    # Чтение текста с описанием задачи
    task_description = st.text_area(
        "Описание задачи", height=120
    ).strip()

    # Чтение текста с исходным кодом
    source_code = st.text_area("Исходный код", height=250)

    if not st.button("Запустить тестирование"):
        return

    workspace = Path(__file__).resolve().parent / "workspace"

    # Запуск ИИ-агента
    try:
        with st.spinner("Выполняется тестирование..."):
            tests, test_results, report = run_pipeline(
                task_description,
                source_code,
                workspace,
                notify=st.info
            )
    except ValueError as error:
        st.warning(str(error))
        return
    except (OSError, RuntimeError) as error:
        st.error(str(error))
        return

    # Отображение результатов
    st.subheader("Сгенерированные тесты")
    st.code(tests, language="python")

    st.subheader("Результаты тестирования")
    st.code(test_results, language="text")

    st.subheader("Отчёт анализа")
    st.markdown(report)


if __name__ == "__main__":
    main()
