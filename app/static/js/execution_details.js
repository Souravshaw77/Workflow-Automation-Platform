document.addEventListener(
    "DOMContentLoaded",
    loadExecution
);

async function loadExecution(){

    const executionId =
    document.getElementById(
        "execution-id-input"
    ).value;

    const response =
    await API.get(

        `/api/v1/executions/${executionId}`

    );

    if(!response.success){

        return;

    }

    const execution =
    response.data;

    document.getElementById(
        "execution-id"
    ).textContent =
    execution.id;

    document.getElementById(
        "workflow-name"
    ).textContent =
    execution.workflow_name;

    document.getElementById(
        "started-at"
    ).textContent =
    execution.started_at;

    document.getElementById(
        "completed-at"
    ).textContent =
    execution.completed_at;

    renderStatus(
        execution.status
    );

    renderLogs(
        execution.logs
    );

}
function renderStatus(status){

    let cls = "draft";

    if(status==="SUCCESS")
        cls="success";

    else if(status==="FAILED")
        cls="failed";

    else if(status==="RUNNING")
        cls="running";

    document.getElementById(
        "execution-status"
    ).innerHTML =

    `<span class="status ${cls}">
        ${status}
    </span>`;

}
function renderLogs(logs){

    const div =
    document.getElementById(
        "execution-timeline"
    );

    div.innerHTML = "";

    logs.forEach(log=>{

        let cls = "draft";

        if(log.status==="SUCCESS")
            cls="success";

        else if(log.status==="FAILED")
            cls="failed";

        else if(log.status==="RUNNING")
            cls="running";

        div.innerHTML += `

<div class="timeline-card">

<h3>

${log.node_name}

</h3>

<p>

<span class="status ${cls}">

${log.status}

</span>

</p>

<p>

<b>Started:</b>

${log.started_at}

</p>

<p>

<b>Completed:</b>

${log.completed_at}

</p>

${
log.output ?
`

<h4>

Output

</h4>

<div class="timeline-output">

${log.output}

</div>

`
:
""
}

${
log.error ?
`

<h4>

Error

</h4>

<div class="timeline-output">

${log.error}

</div>

`
:
""
}

</div>

`;

    });

}