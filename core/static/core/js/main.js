document.addEventListener("DOMContentLoaded", function () {
    const buttons = document.querySelectorAll(".alert-close");
    buttons.forEach(function (button) {
        button.addEventListener("click", function () {
            const alert = button.closest(".alert");
            if (alert) {
                alert.remove();
            }
        });
    });

    const deleteLinks = document.querySelectorAll(".small-link[href*='eliminar']");
    deleteLinks.forEach(function (link) {
        link.addEventListener("click", function (event) {
            if (!confirm("¿Deseas eliminar este artículo? Esta acción no se puede deshacer.")) {
                event.preventDefault();
            }
        });
    });
});
