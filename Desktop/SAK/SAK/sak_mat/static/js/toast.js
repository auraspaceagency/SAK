// <!-- main toastify -->
function showToast(message, type = "success") {
    let bgColor = "#2e7d32"; // success

    if (type === "error") bgColor = "#b83227";
    if (type === "info") bgColor = "#1565c0";

    Toastify({
        text: message,
        duration: 3500,
        gravity: "top",
        position: "right",
        close: true,
        stopOnFocus: true,
        style: {
            background: bgColor,
            borderRadius: "8px",
            fontSize: "14px"
        }
    }).showToast();
}