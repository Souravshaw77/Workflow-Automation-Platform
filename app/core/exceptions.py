class AppException(Exception):
    """
    Base application exception.
    """

    status_code = 400
    message = "Application error"

    def __init__(self, message=None):
        if message:
            self.message = message
        super().__init__(self.message)


class EmailAlreadyExistsException(AppException):
    status_code = 409
    message = "Email already exists"
class OrganizationAlreadyExistsException(AppException):
    status_code = 409
    message = "Organization slug already exists"


class InvalidCredentialsException(AppException):
    status_code = 401
    message = "Invalid email or password"


class UserNotFoundException(AppException):
    status_code = 404
    message = "User not found"


class UnauthorizedException(AppException):
    status_code = 401
    message = "Unauthorized"


class ForbiddenException(AppException):
    status_code = 403
    message = "Forbidden"
class ResourceNotFoundException(AppException):

    status_code = 404

    def __init__(self, message="Resource not found"):
        self.message = message