import tiktoken

def count_tokens(text: str, model_name: str = "gpt-3.5-turbo") -> int:
    """
    Returns the number of tokens in `text` when encoded for the specified model.

    :param text: The input string to tokenize.
    :param model_name: The model whose encoding should be used (e.g., "gpt-3.5-turbo", "gpt-4").
    :return: The number of tokens.
    """
    # Get the appropriate encoding for the model
    encoding = tiktoken.encoding_for_model(model_name)
    # Encode the text and count the tokens
    token_ids = encoding.encode(text)
    return len(token_ids)
