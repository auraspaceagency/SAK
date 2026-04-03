document.getElementById("editBtn").onclick = function () {
    document.querySelectorAll(".view-text").forEach(el => el.classList.add("hidden"));
    document.querySelectorAll(".edit-input").forEach(el => el.classList.remove("hidden"));

    document.getElementById("editBtn").classList.add("hidden");
    document.getElementById("saveBtn").classList.remove("hidden");
};
