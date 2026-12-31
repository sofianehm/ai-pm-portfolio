from dataclasses import dataclass

@dataclass
class CallRecord:
    message_id: str
    model: str
    prompt_version: str
    input_tokens: int
    output_tokens: int
    cost: float
    latency: float
    stop_reason: str
    response: str

C01 = CallRecord(message_id="C01", model="claude-haiku-5-5", prompt_version="v1", input_tokens=900, output_tokens=200, cost=0.00019, latency=0.1, stop_reason="max_tokens", response="Hello, how can I help you?")
# print(C01.cost)   # C01