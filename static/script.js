function getCareer() {
  const subject = document.getElementById("subject").value;
  const skill = document.getElementById("skill").value;

  fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ subject: subject, skill: skill })
  })
  .then(response => response.json())
  .then(data => {
    document.getElementById("result").innerText = data.career;
    document.getElementById("result-box").style.display = "block"; // show result box
  })
  .catch(error => {
    document.getElementById("result").innerText = "⚠️ Something went wrong!";
    document.getElementById("result-box").style.display = "block";
  });
}
