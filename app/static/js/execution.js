console.log("executions.js loaded");
document.addEventListener(
    "DOMContentLoaded",
    loadExecutions
);

async function loadExecutions(){

    const response =
    await API.get(
        "/api/v1/executions"
    );

    if(!response.success){

        return;

    }

    const tbody =
    document.getElementById(
        "execution-history"
    );

    tbody.innerHTML="";

    response.data.forEach(execution=>{

        let cls="draft";

        if(execution.status==="SUCCESS")
            cls="success";

        if(execution.status==="FAILED")
            cls="failed";

        if(execution.status==="RUNNING")
            cls="running";

        tbody.innerHTML += `

<tr>

<td>

#${execution.id}

</td>

<td>

${execution.workflow_name}

</td>

<td>

<span class="status ${cls}">

${execution.status}

</span>

</td>

<td>

${execution.started_at}

</td>

<td>

<button
onclick="viewExecution(${execution.id})">

View

</button>

</td>

</tr>

`;

    });

}

function viewExecution(id){

    window.location.href =
    `/executions/${id}`;

}