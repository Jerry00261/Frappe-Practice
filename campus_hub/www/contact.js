const form = document.getElementById("contact-form");

form.addEventListener("submit", (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const data = Object.fromEntries(formData);

    frappe.call({
        method: "campus_hub.api.create_contact_request",
        type: "POST",
        args: data,

        callback: function(response) {
            console.log("Success:", response);
        },

        error: function(error) {
            console.error("Error:", error);
        }
    });
});