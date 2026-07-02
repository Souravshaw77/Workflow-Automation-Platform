document
.getElementById("register-btn")
.addEventListener(
"click",
register
);

async function register(){

    const response =
    await API.post(

        "/api/v1/auth/register",

        {

            name:
            document.getElementById("name").value,

            email:
            document.getElementById("email").value,

            password:
            document.getElementById("password").value

        }

    );

    if(response.success){

    alert("Registration Successful");

    window.location="/";

    }else{

    let msg = response.message;

    if(response.errors){

        for(const key in response.errors){

            msg += "\n" + key + ": " + response.errors[key].join(", ");

        }

    }

    alert(msg);

}}