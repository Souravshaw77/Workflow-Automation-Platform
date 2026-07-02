const API = {

    async request(url, options = {}) {

        const token = localStorage.getItem("access_token");

        const headers = {
            "Content-Type": "application/json",
            ...options.headers,
        };

        if (
    token &&
    !url.includes("/auth/login") &&
    !url.includes("/auth/register")
) {
            headers["Authorization"] = `Bearer ${token}`;
        }

        const response = await fetch(url, {
            ...options,
            headers,
        });

        if (response.status === 401) {

            localStorage.removeItem("access_token");

            window.location.href = "/";

            return;
        }

        return response.json();
    },

    get(url) {
        return this.request(url);
    },

    post(url, body) {
        return this.request(url, {
            method: "POST",
            body: JSON.stringify(body),
        });
    },

    put(url, body) {
        return this.request(url, {
            method: "PUT",
            body: JSON.stringify(body),
        });
    },

    patch(url, body) {
        return this.request(url, {
            method: "PATCH",
            body: JSON.stringify(body),
        });
    },

    delete(url) {
        return this.request(url, {
            method: "DELETE",
        });
    }
};