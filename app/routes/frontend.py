from flask import Blueprint, render_template

frontend_bp = Blueprint(
    "frontend",
    __name__,
)

@frontend_bp.get("/")
def login_page():

    return render_template(
        "login.html"
    )


@frontend_bp.get("/register")
def register_page():

    return render_template(
        "register.html"
    )


@frontend_bp.get("/dashboard")
def dashboard_page():

    return render_template(
        "dashboard.html"
    )
@frontend_bp.get("/organizations")
def organizations_page():
    return render_template("organizations.html")


@frontend_bp.get("/workflows")
def workflows_page():
    return render_template("workflows.html")



@frontend_bp.get("/workflow-builder/<int:workflow_id>")
def workflow_builder(workflow_id):

    return render_template(
        "workflow_builder.html",
        workflow_id=workflow_id,
    )
@frontend_bp.get("/executions")
def executions_page():

    return render_template(
        "executions.html"
    )
@frontend_bp.get("/executions/<int:execution_id>")
def execution_details_page(execution_id):

    return render_template(

        "execution_details.html",

        execution_id=execution_id,

    )