frappe.ui.form.on("Contact Request", {
    refresh(frm) {
        frm.toggle_enable("message", frm.doc.status !== "Closed");

        frm.add_custom_button("Test API", async () => {
            const response = await frappe.call({
                method: "campus_hub.api.hello",
                args: {
                    full_name: frm.doc.full_name
                }
            });

            frappe.msgprint(frappe.utils.escape_html(response.message));
        });

        if (!frm.is_new() && frm.doc.status !== "Closed") {
            frm.add_custom_button("Close Request", () => {
                frappe.confirm(
                    "Are you sure you want to close this request?",
                    async () => {
                        await frm.set_value("status", "Closed");
                        await frm.save();
                    }
                );
            });
        }
    },

    status(frm) {
        frm.toggle_enable("message", frm.doc.status !== "Closed");
    }
});