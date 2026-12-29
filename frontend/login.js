async function login(event) {
  event.preventDefault();
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  const response = await fetch("/api/v2/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username: username })
  });

  const result = await response.json();
  document.getElementById("message").textContent = response.ok ? result.message : "Login failed";
}

document.getElementById("login-form").addEventListener("submit", login);
