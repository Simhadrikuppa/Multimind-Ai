
def get_chat_history(messages):
    """
    Convert chat messages into a text format
    that can be sent to our AI agents.
    """

    history = ""

    for message in messages:
        role = message["role"].capitalize()
        content = message["content"]

        history += f"{role}: {content}\n"

    return history
