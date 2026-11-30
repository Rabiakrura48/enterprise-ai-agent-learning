import requests

# Local LLM configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

# User question
# user_prompt = """
# Explain what an AI agent is.
# Give me one real-world enterprise example.
# """

# # Send request to local LLM
# payload = {
#     "model": MODEL,
#     "messages": [
#         {
#             "role": "system",
#             "content": "You are an AI agent development tutor."
#         },
#         {
#             "role": "user",
#             "content": user_prompt
#         }
#     ],
#     "stream": False
# }

# response = requests.post(
#     OLLAMA_URL,
#     json=payload,
#     timeout=120
# )
# response.raise_for_status()

# # Extract LLM response
# result = response.json()

# answer = result["message"]["content"]

# print("AI AGENT RESPONSE:")
# print(answer)


# User question
# user_prompt2 = """
# Explain explain EDI 850.
# identify five common sales-order validation rules.
# """

# Send request to local LLM
# payload2 = {
#     "model": MODEL,
#     "messages": [
#         {
#             "role": "system",
#             "content": "You are an AI agent as a SAP business analyst."
#         },
#         {
#             "role": "user",
#             "content": user_prompt2
#         }
#     ],
#     "stream": False
# }

# response2 = requests.post(
#     OLLAMA_URL,
#     json=payload2,
#     timeout=120
# )

# response2.raise_for_status()

# Extract LLM response
# result2 = response2.json()

# answer2 = result2["message"]["content"]

# print("AI AGENT RESPONSE:")
# print(answer2)


# User question
user_prompt3 = """
You are an SAP EDI 850 validation expert.

Analyze the EDI 850 transaction.

Identify five common sales order validation rules.

Return ONLY valid JSON using this structure:
{
    "transaction": "EDI 850",
    "description": "",
    "validation_rules": [
        {
            "rule_name": "",
            "business_description": "",
            "validation_logic": "",
            "severity": ""
        }
    ]
}

"""
# Send request to local LLM
payload3 = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": "You are an AI agent as a SAP business analyst."
        },
        {
            "role": "user",
            "content": user_prompt3
        }
    ],
    "stream": False
}

response3 = requests.post(
    OLLAMA_URL,
    json=payload3,
    timeout=120
)

response3.raise_for_status()
result3 = response3.json()
answer3 = result3["message"]["content"]
print("AI Response")
print(answer3)