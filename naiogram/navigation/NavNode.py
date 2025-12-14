

class NavNode:
    def __init__(self, name, handlers=None, buttons=None, children=None):
        self.name = name
        self.handlers = handlers or {}
        self.buttons = buttons or []
        self.children = children or []
        
    def add_child(self, child):
        self.children.append(child)
        return self
    
    async def render(self, user_id, i18n):
        # i18n dan matn va buttonlarni olib, message strukturasini qaytaradi
        text = i18n.get(self.name, self.text)
        # buttonlarni ham i18n asosida tuzish mumkin
        return {"text": text, "buttons": self.buttons}
