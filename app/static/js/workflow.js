document.addEventListener("DOMContentLoaded", () => {

    loadWorkflows();

    const modal = document.getElementById("workflow-modal");
    const createBtn = document.getElementById("create-btn");
    const closeBtn = document.querySelector(".close");
    const form = document.getElementById("workflow-form");

    createBtn.onclick = () => {

    document.getElementById(
        "workflow-form"
    ).reset();

    document.getElementById(
        "workflow-id"
    ).value = "";

    document.getElementById(
        "submit-btn"
    ).innerText = "Create Workflow";

    modal.style.display = "flex";

};

    closeBtn.onclick = () => {
        modal.style.display = "none";
    };

    window.onclick = (event) => {
        if (event.target === modal) {
            modal.style.display = "none";
        }
    };

    form.addEventListener("submit", createWorkflow);

});

async function loadWorkflows() {

    const response = await API.get(
        "/api/v1/workflows"
    );

    if (!response || !response.success)
        return;

    const tbody = document.getElementById(
        "workflow-table"
    );

    tbody.innerHTML = "";

    response.data.forEach(workflow => {

        tbody.innerHTML += `
            <tr>
                <td>${workflow.id}</td>
                <td>${workflow.name}</td>
                <td>${workflow.status}</td>
                <td>${workflow.version}</td>
                <td>
                    <button onclick="editWorkflow(${workflow.id})">
                        Edit
                    </button>

                    <button onclick="deleteWorkflow(${workflow.id})">
                        Delete
                    </button>

                    <button onclick="builder(${workflow.id})">
                        Open
                    </button>
                </td>
            </tr>
        `;

    });

}

async function createWorkflow(event) {

    event.preventDefault();

    const id = document.getElementById(
        "workflow-id"
    ).value;

    const payload = {

        name: document.getElementById(
            "workflow-name"
        ).value,

        description: document.getElementById(
            "workflow-description"
        ).value

    };

    let response;

    if (id) {

        response = await API.patch(
            `/api/v1/workflows/${id}`,
            payload
        );

    } else {

        response = await API.post(
            "/api/v1/workflows",
            payload
        );

    }

    if (response.success) {

        document.getElementById(
            "workflow-form"
        ).reset();

        document.getElementById(
            "workflow-id"
        ).value = "";

        document.getElementById(
            "submit-btn"
        ).innerText = "Create Workflow";

        document.getElementById(
            "workflow-modal"
        ).style.display = "none";

        loadWorkflows();

    } else {

        alert(response.message);

    }

}

async function editWorkflow(id) {

    const response = await API.get(
        `/api/v1/workflows/${id}`
    );

    if (!response.success) {
        alert(response.message);
        return;
    }

    const workflow = response.data;

    document.getElementById(
        "workflow-id"
    ).value = workflow.id;

    document.getElementById(
        "workflow-name"
    ).value = workflow.name;

    document.getElementById(
        "workflow-description"
    ).value = workflow.description || "";

    document.getElementById(
        "submit-btn"
    ).innerText = "Update Workflow";

    document.getElementById(
        "workflow-modal"
    ).style.display = "flex";

}

async function deleteWorkflow(id) {

    const confirmed = confirm(
        "Delete this workflow?"
    );

    if (!confirmed)
        return;

    const response = await API.delete(
        `/api/v1/workflows/${id}`
    );

    if (response && response.success) {

        loadWorkflows();

    } else {

        alert(
            response?.message || "Delete failed."
        );

    }

}

function builder(id) {

    window.location.href =
        `/workflow-builder/${id}`;

}