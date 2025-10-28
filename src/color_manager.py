from enum import Enum


class UiMode(Enum):
    DarkMode = 1
    LightMode = 2


class RoleType(Enum):
    Background = 1
    Surface = 2
    Primary = 3
    Secondary = 4
    Accent = 5
    TextPrimary = 6
    TextSecondary = 7
    Error = 8
    Success = 9


dark_mode = {
    RoleType.Background: "#202020",
    RoleType.Surface: "#333333",
    RoleType.Primary: "#4A90E2",
    RoleType.Secondary: "#50E3C2",
    RoleType.Accent: "#F5A623",
    RoleType.TextPrimary: "#E0E0E0",
    RoleType.TextSecondary: "#B0B0B0",
    RoleType.Error: "#E74C3C",
    RoleType.Success: "#27AE60",
}

light_mode = {
    RoleType.Background: "#F5F5F5",
    RoleType.Surface: "#E8E8E8",
    RoleType.Primary: "#4A90E2",
    RoleType.Secondary: "#50E3C2",
    RoleType.Accent: "#F5A623",
    RoleType.TextPrimary: "#212121",
    RoleType.TextSecondary: "#757575",
    RoleType.Error: "#E74C3C",
    RoleType.Success: "#27AE60",
}


class ColorManager:
    _uiMode = UiMode.LightMode

    @classmethod
    def get(cls, role: RoleType):
        match (cls._uiMode):
            case UiMode.LightMode:
                return light_mode[role]
            case UiMode.DarkMode:
                return dark_mode[role]

    @classmethod
    def get_mode(cls):
        return cls._uiMode

    @classmethod
    def set_mode(cls, mode: UiMode):
        cls._uiMode = mode


if __name__ == "__main__":
    print("Backgroun color is: " + ColorManager.get(RoleType.Background))
    print(f"Current UIMode is: {ColorManager.get_mode()}")
