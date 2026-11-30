const search = document.getElementById("taskSearch");
const filter = document.getElementById("taskFilter");
const rows = [...document.querySelectorAll(".task-row")];
function updateTasks() {
  const query = (search?.value || "").toLowerCase().trim();
  const status = filter?.value || "all";
  rows.forEach(row => {
    const matchesText = row.dataset.search.includes(query);
    const matchesStatus = status === "all" || row.dataset.status === status;
    row.hidden = !(matchesText && matchesStatus);
  });
}
search?.addEventListener("input", updateTasks);
filter?.addEventListener("change", updateTasks);
document.querySelectorAll('input[type="date"]').forEach(input => {
  input.addEventListener("change", () => {
    if (input.value && input.value < new Date().toISOString().slice(0, 10)) {
      input.setCustomValidity("Choose today or a future date.");
    } else input.setCustomValidity("");
  });
});
