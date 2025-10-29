import uuid


class Database:
    notes = []

    @classmethod
    def save_note(cls, title: str, body: str) -> tuple[bool, str]:
        if not title or not body:
            return (False, None)

        id = uuid.uuid4()
        newDict = {"id": id, "title": title, "text": body}
        cls.notes.append(newDict)
        return (True, id)

    @classmethod
    def update_note(cls, id: str, text: str) -> bool:
        for d in cls.notes:
            if d["id"] == id:
                d["text"] = text
                return True
        return False

    @classmethod
    def get_note(cls, id: str) -> dict:
        for d in cls.notes:
            if d["id"] == id:
                return d
        return None

    @classmethod
    def delete_note(cls, id: str) -> bool:
        cls.notes = [d for d in cls.notes if d["id"] != id]
        return True

    @classmethod
    def get_notes(cls) -> list:
        return cls.notes
