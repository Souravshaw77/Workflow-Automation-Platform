document.addEventListener(
    "DOMContentLoaded",
    loadDashboard
);

async function loadDashboard(){

    const response = await API.get(
        "/api/v1/dashboard"
    );

    if(!response.success){

        return;

    }

    const data = response.data;

    document.getElementById(
        "workflow-count"
    ).textContent =
    data.workflow_count;

    document.getElementById(
        "execution-count"
    ).textContent =
    data.execution_count;

    document.getElementById(
        "success-rate"
    ).textContent =
    data.success_rate + "%";

    const running =
    data.recent_executions.filter(
        e=>e.status==="RUNNING"
    ).length;

    document.getElementById(
        "running-count"
    ).textContent =
    running;

    loadWorkflows(
        data.recent_workflows
    );

    loadExecutions(
        data.recent_executions
    );

}

function loadWorkflows(workflows){

    const tbody =
    document.getElementById(
        "workflow-table"
    );

    tbody.innerHTML="";

    workflows.forEach(workflow=>{

        tbody.innerHTML+=`

<tr>

<td>

${workflow.name}

</td>

<td>

<span class="status draft">

${workflow.status}

</span>

</td>

</tr>

`;

    });

}

function loadExecutions(executions){

    const tbody =
    document.getElementById(
        "execution-table"
    );

    tbody.innerHTML="";

    executions.forEach(execution=>{

        let cls="draft";

        if(
            execution.status==="SUCCESS"
        ){

            cls="success";

        }

        if(
            execution.status==="FAILED"
        ){

            cls="failed";

        }

        if(
            execution.status==="RUNNING"
        ){

            cls="running";

        }

        tbody.innerHTML+=`

<tr>

<td>

#${execution.id}

</td>

<td>

<span class="status ${cls}">

${execution.status}

</span>

</td>

</tr>

`;

    });

}