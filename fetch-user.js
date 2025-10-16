const url = "https://jsonplaceholder.typicode.com/users/1";

const statusEl = document.getElementById('status');
const profileEl = document.getElementById('profile');
const nameEl = document.getElementById('name');
const emailEl = document.getElementById('email');

async function loadUser() {
  try {
    statusEl.textContent = 'Loading...';
    profileEl.style.display = 'none';

    const res = await fetch(url, { method: 'GET' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);

    const user = await res.json();
    nameEl.textContent = user.name;
    emailEl.textContent = user.email;

    statusEl.style.display = 'none';
    profileEl.style.display = '';
  } catch (err) {
    statusEl.textContent = `Error loading user: ${err.message}`;
    profileEl.style.display = 'none';
  }
}

loadUser();
