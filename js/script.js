// Toggle sections (login/register/dashboard)
function showSection(id) {
  let sections = ["login-section", "register-section", "dashboard-section"];
  sections.forEach(sec => {
    let el = document.getElementById(sec);
    if (el) el.style.display = "none";
  });
  document.getElementById(id).style.display = "block";
}

// Form validation (no empty fields)
function validateForm(formId) {
  let form = document.getElementById(formId);
  let inputs = form.querySelectorAll("input");
  for (let input of inputs) {
    if (input.value.trim() === "") {
      alert("Please fill all fields!");
      return false;
    }
  }
  return true;
}

// Medication reminder alerts
function startReminders(meds) {
  meds.forEach(med => {
    let [h, m] = med.time.split(":");
    let now = new Date();
    let reminderTime = new Date();
    reminderTime.setHours(h, m, 0, 0);

    let diff = reminderTime.getTime() - now.getTime();
    if (diff > 0) {
      setTimeout(() => {
        alert(`Reminder: Take ${med.name} (${med.dosage})`);
      }, diff);
    }
  });
}

// AJAX update status (Taken / Missed)
function updateStatus(medId, status) {
  fetch(`/update_status/${medId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status: status })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) {
      location.reload();
    } else {
      alert("Error updating status");
    }
  });
}
