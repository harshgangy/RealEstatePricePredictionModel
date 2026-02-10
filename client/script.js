const API_URL = "http://127.0.0.1:5000";

// load locations on page load
window.onload = function () {
    fetch(API_URL + "/get_locations")
        .then(res => res.json())
        .then(data => {
            const locationSelect = document.getElementById("location");
            data.locations.forEach(loc => {
                const option = document.createElement("option");
                option.value = loc;
                option.text = loc;
                locationSelect.appendChild(option);
            });
        });
};

function predictPrice() {
    const data = {
        location: document.getElementById("location").value,
        total_sqft: document.getElementById("sqft").value,
        bath: document.getElementById("bath").value,
        bhk: document.getElementById("bhk").value
    };

    fetch(API_URL + "/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(result => {
        document.getElementById("result").innerText =
            "₹ " + result.predicted_price_lakh + " Lakhs";
    })
    .catch(() => {
        alert("Backend not reachable");
    });
}
