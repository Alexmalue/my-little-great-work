const form = document.querySelector("#task-form");
const input = document.querySelector("#task");
const taskList = document.querySelector("#task-list");

let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

function saveTasks() {
  localStorage.setItem("tasks", JSON.stringify(tasks));
}

function renderTasks() {
  taskList.innerHTML = "";

  for (let index = 0; index < tasks.length; index++) {
    const task = tasks[index];

    const taskItem = document.createElement("li");
    taskItem.dataset.index = index;

    if (task.completed) {
      taskItem.classList.add("completed");
    }

    taskItem.append(document.createTextNode(task.text));

    const deleteButton = document.createElement("button");
    deleteButton.type = "button";
    deleteButton.textContent = "Delete";
    deleteButton.classList.add("delete-task");

    taskItem.append(" ", deleteButton);
    taskList.appendChild(taskItem);
  }
}

form.addEventListener("submit", function (event) {
  event.preventDefault();

  const taskText = input.value.trim();

  if (taskText === "") {
    return;
  }

  tasks.push({
    text: taskText,
    completed: false
  });

  saveTasks();
  renderTasks();

  input.value = "";
  input.focus();
});

taskList.addEventListener("click", function (event) {
  const taskItem = event.target.closest("li");

  if (!taskItem) {
    return;
  }

  const index = Number(taskItem.dataset.index);

  if (event.target.matches(".delete-task")) {
    tasks.splice(index, 1);
  } else {
    tasks[index].completed = !tasks[index].completed;
  }

  saveTasks();
  renderTasks();
});

renderTasks();
