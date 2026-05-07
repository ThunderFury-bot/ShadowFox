async function predictPrice() {

    const data = {
        CRIM: parseFloat(document.getElementById("CRIM").value),
        ZN: parseFloat(document.getElementById("ZN").value),
        INDUS: parseFloat(document.getElementById("INDUS").value),
        CHAS: parseFloat(document.getElementById("CHAS").value),
        NOX: parseFloat(document.getElementById("NOX").value),
        RM: parseFloat(document.getElementById("RM").value),
        AGE: parseFloat(document.getElementById("AGE").value),
        DIS: parseFloat(document.getElementById("DIS").value),
        RAD: parseFloat(document.getElementById("RAD").value),
        TAX: parseFloat(document.getElementById("TAX").value),
        PTRATIO: parseFloat(document.getElementById("PTRATIO").value),
        B: parseFloat(document.getElementById("B").value),
        LSTAT: parseFloat(document.getElementById("LSTAT").value)
    };

    const response = await fetch(
        "http://127.0.0.1:5000/predict",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );

    const result = await response.json();

    document.getElementById("result").innerHTML =
        "Predicted Price: $" + result.predicted_price;
}