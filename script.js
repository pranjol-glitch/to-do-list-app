const input = document.getElementById('taskInput');
const label = document.getElementById('floatingLabel');
let labelAnimated = false;

input.addEventListener('input', () => {
  if (input.value.trim() !== '' && !labelAnimated) {
    label.classList.remove('fly-in');
    void label.offsetWidth;
    label.classList.add('fly-out');
    labelAnimated = true;
  }
});

input.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    addTask();
  }
});

function addTask() {
  const taskText = input.value.trim();
  if (taskText === '') return;

  const li = document.createElement('li');
  li.innerHTML = `
    <span>${taskText}</span>
    <div class="actions">
      <button onclick="toggleDone(this)">✅</button>
      <button onclick="deleteTask(this)">🗑️</button>
    </div>
  `;
  document.getElementById('taskList').appendChild(li);

  input.value = '';
  label.classList.remove('fly-out');
  label.classList.remove('fly-in');
  void label.offsetWidth;
  label.classList.add('fly-in');
  labelAnimated = false;
}

function deleteTask(btn) {
  const li = btn.closest('li');
  li.remove();
}

function toggleDone(btn) {
  const li = btn.closest('li');
  li.classList.toggle('done');
}
