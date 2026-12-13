from langchain_groq import ChatGroq
from dotenv import load_dotenv
from ..schema import AnalysisResult

load_dotenv()

model = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.2,
    reasoning_format="hidden"
)

structured_model = model.with_structured_output(AnalysisResult, method="json_mode")
