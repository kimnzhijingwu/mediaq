import enum


class EnumModuleCategory(enum.Enum):
    Health = "Health"
    JobRole = "JobRole"


class EnumModuleType(enum.Enum):
    Standard = "Standard"
    Custom = "Custom"


class EnumModuleStatus(enum.Enum):
    Approved = "Approved"
    Pending = "Pending"
