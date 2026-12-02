const searchInput = document.getElementById("searchInput");
const filterSelect = document.getElementById("filterSelect");
const taskRows = Array.from(document.querySelectorAll(".task-row"));

function filterTasks() {
  const query = (searchInput?.value || "").trim().toLowerCase();
  const status = filterSelect?.value || "all";
  taskRows.forEach(row => {
    const matchesText = (row.dataset.search || "").includes(query);
    const matchesStatus = status === "all" || row.dataset.status === status;
    row.style.display = matchesText && matchesStatus ? "flex" : "none";
  });
}
searchInput?.addEventListener("input", filterTasks);
filterSelect?.addEventListener("change", filterTasks);

// Prevent selecting a past date for a new study task.
const dueDate = document.getElementById("due_date");
if (dueDate) {
  const today = new Date();
  const localDate = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
    .toISOString().slice(0, 10);
  dueDate.min = localDate;
}
