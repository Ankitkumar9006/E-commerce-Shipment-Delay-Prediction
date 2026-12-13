async function predictDelivery() {

    const button = document.querySelector("button");

    // Disable button while predicting
    button.disabled = true;
    button.innerHTML = "Predicting...";

    const data = {
        Warehouse_block: document.getElementById("warehouse").value,
        Mode_of_Shipment: document.getElementById("shipment").value,
        Customer_care_calls: parseInt(document.getElementById("calls").value),
        Customer_rating: parseInt(document.getElementById("rating").value),
        Cost_of_the_Product: parseInt(document.getElementById("cost").value),
        Prior_purchases: parseInt(document.getElementById("purchases").value),
        Product_importance: document.getElementById("importance").value,
        Gender: document.getElementById("gender").value,
        Discount_offered: parseInt(document.getElementById("discount").value),
        Weight_in_gms: parseInt(document.getElementById("weight").value)
    };

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        const now = new Date().toLocaleTimeString();

        document.getElementById("result").innerHTML =
        `
        Prediction: <b>${result.prediction}</b>
        <br>
        <small> Updated: ${now}</small>
        `;

    } catch (error) {

        document.getElementById("result").innerHTML =
            "❌ Error while getting prediction";

        console.error(error);

    } finally {

        button.disabled = false;
        button.innerHTML = "Predict Delivery";
    }
}