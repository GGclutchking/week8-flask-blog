// Auto hide alert messages after 3 seconds

setTimeout(function () {

    let alerts = document.querySelectorAll(".alert");

    alerts.forEach(function(alert) {

        alert.style.display = "none";

    });

}, 3000);
