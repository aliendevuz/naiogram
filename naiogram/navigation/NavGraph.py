from .NavNode import NavNode


class NavGraph:
    def __init__(self, name: str, child: NavNode, handlers=None, buttons=None):
        self.name = name
        self.child = child
        self.handlers = handlers or {}
        self.buttons = buttons or []
    
    async def render(self, user_id, i18n):
        # i18n dan matn va buttonlarni olib, message strukturasini qaytaradi
        # text = i18n.get(self.name, self.text)
        # buttonlarni ham i18n asosida tuzish mumkin
        # TODO i18n actually gets languages
        return {"text": i18n}# TODO, "buttons": self.buttons}
