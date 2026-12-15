"""python claim-triage/src/hello_llm.py - First API calls: tokens, cost, latency and output variability."""

import time
from dotenv import load_dotenv
from anthropic import Anthropic

# Client creation
load_dotenv()       
client = Anthropic()

# Insurance claim example
insurance_claim = "Sinistre du 29/11/2026 (contrat n°98764321) : en revenant au parking du centre commercial, j'ai trouvé la vitre conducteur de ma voiture cassée. Rien n'a été volé, mais l'autoradio a été arraché à moitié et la portière est rayée."

# LLM Responses Storage
responses = []

# Usage cost
price_input = 0.1  # $0.1 per 1M tokens for input
price_output = 0.5  # $0.5 per 1M tokens for output

# Loop to call the LLM multiple times for variability
for i in range(5):
    start_time = time.perf_counter()
    
    # LLM call
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        system="Tu es un expert en assurance, spécialiste en sinistres. Tu dois analyser le sinistre que ton client a déclaré et proposer une classification du sinistre parmi les catégories : 'dégât des eaux', 'vol', 'incendie', 'bris de glace', 'accident de la circulation', 'autre'. Pour chaque demande, Réponds uniquement par le nom de la catégorie, sans ponctuation ni explication.",
        messages=[
            {"role": "user", "content": f"Classifie le sinistre suivant : {insurance_claim}"}
        ],
    )

    latency = time.perf_counter() - start_time # in seconds
    usage_cost = (response.usage.output_tokens * price_output + response.usage.input_tokens * price_input) / 1000000  # in dollars

    print(f"""
    "stop reason": {response.stop_reason}
    """)

    print(f"""
    "response": {response.content[-1].text},
    "input tokens used": {response.usage.input_tokens},
    "output tokens used": {response.usage.output_tokens},
    "usage cost": {usage_cost:.6f},
    "latency": {latency:.2f}
    """)
    
    # Store response and metrics
    responses.append(response.content[-1].text)


print(responses)