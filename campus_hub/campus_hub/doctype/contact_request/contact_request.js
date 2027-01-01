frappe.ui.form.on("Contact Request", {
    refresh(frm) {
        frm.toggle_enable("message", frm.doc.status !== "Closed");
    },

    status(frm) {
        frm.toggle_enable("message", frm.doc.status !== "Closed");
    }
});