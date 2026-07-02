from flask import Blueprint
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
)

from app.services.dashboard_service import DashboardService
from app.utils.response import success_response

dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/api/v1/dashboard",
)


@dashboard_bp.get("")
@jwt_required()
def dashboard():

    data = DashboardService.get_dashboard(
        int(get_jwt_identity())
    )

    return success_response(
        "Dashboard fetched successfully",
        data,
    )