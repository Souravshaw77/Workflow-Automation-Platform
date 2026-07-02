// ===============================
// FlowForge Workflow Builder
// Part 1 - Initialization
// ===============================

let nodes = [];
let editingIndex = -1;

const workflowId = document.getElementById("workflow-id").value;

const stepModal = document.getElementById("step-modal");
const nodeType = document.getElementById("node-type");
const dynamicFields = document.getElementById("dynamic-fields");

const addStepBtn = document.getElementById("add-step-btn");
const addNodeBtn = document.getElementById("add-node");
const closeModalBtn = document.getElementById("close-modal");

const workflowList = document.getElementById("workflow-nodes");

const saveBtn = document.getElementById("save-workflow");
const executeBtn = document.getElementById("execute-workflow");


// ===============================
// Initialize
// ===============================

document.addEventListener("DOMContentLoaded", () => {

    loadWorkflow();

});


// ===============================
// Modal
// ===============================

addStepBtn.onclick = () => {

    editingIndex = -1;

    nodeType.value = "manual";

    renderFields("manual");

    stepModal.style.display = "flex";

};

closeModalBtn.onclick = () => {

    stepModal.style.display = "none";

};

window.onclick = (e) => {

    if (e.target === stepModal) {

        stepModal.style.display = "none";

    }

};

nodeType.onchange = () => {

    renderFields(nodeType.value);

};


// ===============================
// Dynamic Fields
// ===============================

function renderFields(type){

    switch(type){

        case "manual":

            dynamicFields.innerHTML = "";

            break;

        case "delay":

            dynamicFields.innerHTML = `

                <label>Seconds</label>

                <input
                    id="seconds"
                    type="number"
                    value="5"
                    min="1"
                >

            `;

            break;

        case "http_request":

            dynamicFields.innerHTML = `

                <label>URL</label>

                <input
                    id="url"
                    placeholder="https://..."

                >

                <label>Method</label>

                <select id="method">

                    <option>GET</option>

                    <option>POST</option>

                    <option>PUT</option>

                    <option>DELETE</option>

                </select>

            `;

            break;

        case "condition":

            dynamicFields.innerHTML = `

                <label>Source Node</label>

                <input id="source">

                <label>Field</label>

                <input id="field">

                <label>Operator</label>

                <select id="operator">

                    <option>==</option>

                    <option>!=</option>

                    <option>></option>

                    <option><</option>

                </select>

                <label>Value</label>

                <input id="value">

            `;

            break;

        case "email":

            dynamicFields.innerHTML = `

                <label>Recipient</label>

                <input id="to">

                <label>Subject</label>

                <input id="subject">

                <label>Body</label>

                <textarea id="body"></textarea>

            `;

            break;

    }

}


// ===============================
// Render Workflow
// ===============================

function renderNodes(){

    const list =
    document.getElementById(
        "workflow-nodes"
    );

    list.innerHTML="";

    nodes.forEach((node,index)=>{

        list.innerHTML += `

<div class="workflow-node">

<h3>

${index+1}. ${node.type.toUpperCase()}

</h3>

<p>

Node ID:
${node.id}

</p>

<p>

Configuration

</p>

<pre>

${JSON.stringify(node.data,null,2)}

</pre>

<br>

<button
onclick="editNode(${index})"
>

Edit

</button>

<button
onclick="deleteNode(${index})"
>

Delete

</button>

</div>

`;

    });

}
// ===============================
// Part 2 - Node CRUD
// ===============================


// Add / Update Node
addNodeBtn.onclick = () => {

    const type = nodeType.value;

    let node = {

        id: Date.now().toString(),

        type: type,

        data: {}

    };

    switch(type){

        case "manual":

            break;

        case "delay":

            node.data.seconds = parseInt(
                document.getElementById(
                    "seconds"
                ).value
            );

            break;

        case "http_request":

            node.data.url =
                document.getElementById(
                    "url"
                ).value;

            node.data.method =
                document.getElementById(
                    "method"
                ).value;
            console.log(node);

            break;
        

        case "condition":

            node.data.source =
                document.getElementById(
                    "source"
                ).value;

            node.data.field =
                document.getElementById(
                    "field"
                ).value;

            node.data.operator =
                document.getElementById(
                    "operator"
                ).value;

            node.data.value =
                document.getElementById(
                    "value"
                ).value;

            break;

        case "email":

            node.data.to =
                document.getElementById(
                    "to"
                ).value;

            node.data.subject =
                document.getElementById(
                    "subject"
                ).value;

            node.data.body =
                document.getElementById(
                    "body"
                ).value;

            break;

    }

    if(editingIndex === -1){

        nodes.push(node);

    }else{

        node.id = nodes[editingIndex].id;

        nodes[editingIndex] = node;

    }

    editingIndex = -1;

    stepModal.style.display = "none";

    renderNodes();
    console.log(nodes);

};



// ===============================
// Delete Node
// ===============================

function deleteNode(index){

    if(!confirm(
        "Delete this node?"
    )){
        return;
    }

    nodes.splice(index,1);

    renderNodes();

}



// ===============================
// Edit Node
// ===============================

function editNode(index){

    editingIndex = index;

    const node = nodes[index];

    nodeType.value = node.type;

    renderFields(node.type);

    switch(node.type){

        case "delay":

            document.getElementById(
                "seconds"
            ).value = node.data.seconds;

            break;

        case "http_request":

            document.getElementById(
                "url"
            ).value = node.data.url;

            document.getElementById(
                "method"
            ).value = node.data.method;

            break;

        case "condition":

            document.getElementById(
                "source"
            ).value = node.data.source;

            document.getElementById(
                "field"
            ).value = node.data.field;

            document.getElementById(
                "operator"
            ).value = node.data.operator;

            document.getElementById(
                "value"
            ).value = node.data.value;

            break;

        case "email":

            document.getElementById(
                "to"
            ).value = node.data.to;

            document.getElementById(
                "subject"
            ).value = node.data.subject;

            document.getElementById(
                "body"
            ).value = node.data.body;

            break;

    }

    stepModal.style.display = "flex";

}



// ===============================
// Clear Builder
// ===============================

function clearBuilder(){

    nodes = [];

    editingIndex = -1;

    renderNodes();

}
// ===============================
// Part 3 - Backend Integration
// ===============================


// -------------------------------
// Load Existing Workflow
// -------------------------------

async function loadWorkflow() {

    const response = await API.get(
        `/api/v1/workflows/${workflowId}`
    );

    if (!response.success) {
        alert(response.message);
        return;
    }

    if (
        response.data.workflow_definition &&
        response.data.workflow_definition.nodes
    ) {

        nodes = response.data.workflow_definition.nodes;

        renderNodes();

    }

}


// -------------------------------
// Generate Sequential Edges
// -------------------------------

function generateEdges() {

    const edges = [];

    for (let i = 0; i < nodes.length - 1; i++) {

        edges.push({

            source: nodes[i].id,

            target: nodes[i + 1].id

        });

    }

    return edges;

}



// -------------------------------
// Save Workflow
// -------------------------------

saveBtn.onclick = saveWorkflow;

async function saveWorkflow() {

    const response = await API.put(

        `/api/v1/workflows/${workflowId}/definition`,

        {

            workflow_definition: {

                nodes: nodes,

                edges: generateEdges()

            }

        }

    );

    if (response.success) {

        alert(
            "Workflow Saved Successfully"
        );

    } else {

        alert(response.message);

    }

}



// -------------------------------
// Execute Workflow
// -------------------------------

executeBtn.onclick = executeWorkflow;

async function executeWorkflow() {

    const response = await API.post(

        `/api/v1/executions/${workflowId}/execute`,

        {}

    );

    if (response.success) {

        alert(

            `Workflow Executed Successfully\n\nExecution ID : ${response.data.execution_id}`

        );

    } else {

        alert(response.message);

    }

}
