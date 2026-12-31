def call_cost(input_tokens, output_tokens, input_price, output_price):
    """Return the cost in $ of a single LLM call (retries and human review not included).

    Prices are in $ per 1M tokens.
    """
    if input_price < 0 or output_price < 0:
        raise ValueError("price cannot be negative")
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


# print(call_cost(900, 200, 0.10, 0.50))
# print(call_cost(900, 200, 2, 10))

def yearly_cost(cost_per_call, calls_per_year):
    """Return the cost in $ of all the LLM calls per year (retries and human review not included).
    """
    if cost_per_call < 0 or calls_per_year < 0:
        raise ValueError("cost and number of calls cannot be negative")
    return cost_per_call * calls_per_year


# print(yearly_cost(call_cost(900, 200, 0.10, 0.50), 31000))
# print(yearly_cost(call_cost(900, 200, 2, 10), 31000))
