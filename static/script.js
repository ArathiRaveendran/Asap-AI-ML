function predict() {

    const data = {
        income: parseFloat(document.getElementById("income").value),
        houseage: parseFloat(document.getElementById("houseage").value),
        rooms: parseFloat(document.getElementById("rooms").value),
        bedrooms: parseFloat(document.getElementById("bedrooms").value),
        population: parseFloat(document.getElementById("population").value),
        occupancy: parseFloat(document.getElementById("occupancy").value),
        latitude: parseFloat(document.getElementById("latitude").value),
        longitude: parseFloat(document.getElementById("longitude").value)
    };

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {

        console.log(result); // 🔥 IMPORTANT for debugging

        document.getElementById("result").innerHTML =
            "🏠 Estimated Price: ₹ " + result.inr;
    })
    .catch(error => {
        document.getElementById("result").innerText =
            "Error in prediction";
        console.log(error);
    });

}