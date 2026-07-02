const form = document.getElementById("login-form");

if (form) {

    form.addEventListener("submit", async (e) => {

        e.preventDefault();

        const email = document.getElementById("email").value;

        const password = document.getElementById("password").value;

        const response = await fetch(
            "/api/v1/auth/login",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json",
                },

                body: JSON.stringify({
                    email,
                    password,
                }),
            }
        );

        const data = await response.json();

        if (data.success) {

            localStorage.setItem(
                "access_token",
                data.data.access_token
            );

            window.location.href = "/dashboard";

        } else {

            alert(data.message);

        }

    });

}

const logoutBtn = document.getElementById("logout-btn");

if (logoutBtn) {

    logoutBtn.addEventListener("click", (e) => {

        e.preventDefault();

        localStorage.removeItem("access_token");

        window.location.href = "/";

    });

}