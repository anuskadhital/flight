function getData() {

    const route = document.getElementById("routeSelect").value;

fetch(`http://127.0.0.1:5001/api/recommendation?route=${route}`)
        .then(res => res.json())
        .then(data => {

            document.getElementById("result").innerHTML = `
                <h2>${data.route}</h2>
                <p><b>Price:</b> $${data.current_price}</p>
                <p><b>Trend:</b> ${data.trend}</p>
                <p><b>Volatility:</b> ${data.volatility}</p>
                <p><b>${data.recommendation}</b></p>
                <p>${data.reason}</p>
            `;
        })
        .catch(err => {
            document.getElementById("result").innerHTML =
                "Error fetching data";
        });
}