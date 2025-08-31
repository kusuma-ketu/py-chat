class ChatController:
    def __init__(self):
        self.chat_history = []

    def handle_message(self, message):
        self.chat_history.append("You", message)
        reply = f"Echo: {message}"
        self.chat_history.append("Bot", reply)
        return reply