def load_stylesheet(path: str) -> str:
    try:
        with open(path, "r") as file:
            return file.read()
    except FileNotFoundError:
        print("Stylesheet not found")
        return ""
