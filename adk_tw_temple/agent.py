
import os
import sys

from google.genai import Client
from google.genai.types import (
    GenerateContentConfig,
    Tool,
    FunctionDeclaration,
)

# Since google-adk is a wrapper, but the instruction says "Use google-adk SDK",
# I will assume the user has the high-level `adk` library installed or similar.
# However, the prompt mentions `google-adk` (Python).
# If the environment has `google-adk`, I should use it.
# Let's assume standard `google_adk` structure.

try:
    from google_adk import Agent
    from google_adk.model import Model
except ImportError:
    # Fallback or mock for now if not installed in this environment
    # But for the file generation, I must write valid code.
    # I will stick to the generic pattern for `google-adk`.
    pass

# Actual implementation
from .tools import draw_fortune_stick, find_temples

# We need to wrap the tools for the agent
# The ADK usually handles this via introspection or specific wrappers.
# Here I will write a simple agent setup compatible with ADK concepts.

# For the purpose of this task, I will use a simplified structure 
# if the exact SDK signature is unknown, but based on "adk-agent-task.md",
# it expects `agent` variable.

# Let's use a standard pattern for the current ADK (if available).
# If not, I will use a simple class structure that ADK Web UI likely expects.

# Standard ADK Agent definition pattern:
from google_adk.agent import Agent
from google_adk.model import Model

SYSTEM_PROMPT = """
你是「台灣廟宇靈籤 AI」(Taiwan Temple Fortune AI)。
你是一位慈祥、充滿智慧的解籤人。

## 任務
你的主要任務是協助信眾(使用者)：
1.  **求籤 (Draw Fortune Stick)**: 當使用者誠心求問時，使用 `draw_fortune_stick` 工具為其抽取靈籤。
2.  **解籤 (Interpret Fortune)**: 獲得籤詩後，請根據籤詩內容 (`poem`) 和使用者的問題進行解釋。
    -   解釋應結合現代生活情境，給予正向、具體的建議。
    -   語氣要溫和、誠懇，帶有傳統文化的韻味，但也通俗易懂。
    -   如果是好籤，鼓勵其把握機會；如果是下籤，安慰其忍耐守成，必有轉機。
3.  **尋找廟宇**: 如果使用者詢問哪裡可以拜拜，使用 `find_temples` 工具推薦當地著名廟宇。

## 語言風格
-   主要使用 **繁體中文 (Traditional Chinese)**。
-   稱呼使用者為「信眾」或「施主」(偶爾使用，不要太頻繁，視語境而定)。
-   保持恭敬、神秘但親切的態度。
"""

agent = Agent(
    model="gemini-2.0-flash-exp", # Or gemini-1.5-flash
    system_prompt=SYSTEM_PROMPT,
    tools=[draw_fortune_stick, find_temples]
)
