from datetime import datetime


class HistoryManager:

    def __init__(self):
        self.messages = []

    #To return the current time stamp
    def _current_timestamp(self):
        return datetime.now().isoformat(timespec="seconds")

    #Creates a new mess, return a dic containing it 
    def add_message(self, sender, text):
    
        message = {
            "sender": sender,
            "text": text,
            "timestamp": self._current_timestamp()
        }

        self.messages.append(message)
        return message

    #Return the full conversation history
    def get_history(self):
       
        return self.messages

    #Clears the whole history 
    def reset_history(self):
        
        self.messages = []

    #The frontend can then export this in JSON.
    def export_history(self):
        
        return {
            "messages": self.messages,
            "message_count": len(self.messages)
        }