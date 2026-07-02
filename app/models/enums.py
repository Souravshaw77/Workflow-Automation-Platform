from enum import Enum


class WorkflowStatus(Enum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ARCHIVED = "ARCHIVED"


class TriggerType(Enum):
    MANUAL = "MANUAL"
    WEBHOOK = "WEBHOOK"
    API = "API"
    SCHEDULE = "SCHEDULE"


class ActionType(Enum):
    EMAIL = "EMAIL"
    HTTP = "HTTP"
    DATABASE = "DATABASE"
    DELAY = "DELAY"
    NOTIFICATION = "NOTIFICATION"


class ExecutionStatus(Enum):
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class RoleType(Enum):
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"
    VIEWER = "VIEWER"
class OrganizationRole(Enum):
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"
    VIEWER = "VIEWER"
class WorkflowStatus(Enum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ARCHIVED = "ARCHIVED"
class TriggerType(Enum):
    MANUAL = "MANUAL"
    WEBHOOK = "WEBHOOK"
    SCHEDULE = "SCHEDULE"