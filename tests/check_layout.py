"""Check that the learning package has matching problems and answers."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


EXPECTED = [
    "00_api_quiz.md",
    "01_lcel_translate.py",
    "02_prompt_parser.py",
    "03_structured_output.py",
    "04_mini_rag.py",
    "05_agent_tools.py",
    "06_final_project_support_agent.py",
    "07_short_term_memory.py",
    "08_streaming_observability.py",
    "09_human_approval.py",
    "10_guardrails_retry_limits.py",
    "11_dynamic_prompt_context.py",
    "12_advanced_support_copilot.py",
]


def main() -> None:
    missing: list[str] = []
    for name in EXPECTED:
        if not (ROOT / "problems" / name).exists():
            missing.append(f"problems/{name}")
        answer_name = name.replace(".md", "_answers.md") if name.endswith(".md") else name
        if not (ROOT / "answers" / answer_name).exists():
            missing.append(f"answers/{answer_name}")

    required_root_files = ["README.md", "API_GUIDE.md", "requirements.txt", ".env.example"]
    for name in required_root_files:
        if not (ROOT / name).exists():
            missing.append(name)

    if missing:
        raise SystemExit("Missing files:\n" + "\n".join(missing))

    print("layout ok")


if __name__ == "__main__":
    main()
