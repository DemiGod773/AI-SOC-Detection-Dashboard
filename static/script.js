let chart;
let alertPlayed = false;

async function getLocation(ip) {
    try {
        const res = await fetch(`https://ipapi.co/${ip}/country_name/`);
        return await res.text();
    } catch {
        return "Unknown";
    }
}

async function fetchData() {
    const res = await fetch('/events');
    const data = await res.json();

    let output = "";
    let requestsData = [];

    for (const item of data.slice(-20).reverse()) {
        let color = "lime";
        let blinkClass = "";

        if (item.threat === "CRITICAL") {
            color = "purple";
            blinkClass = "blink";
            playAlert();
        }
        else if (item.threat === "HIGH") {
            color = "red";
            blinkClass = "blink";
            playAlert();
        }
        else if (item.threat === "MEDIUM") {
            color = "orange";
        }

        let location = await getLocation(item.ip);

        output += `
            <tr class="${item.threat.toLowerCase()} ${blinkClass}">
                <td>${item.time}</td>
                <td>${item.ip}</td>
                <td>${item.requests}</td>
                <td>${item.threat}</td>
                <td>${location}</td>
            </tr>
        `;

        requestsData.push(item.requests);
    }

    document.getElementById("alerts").innerHTML = output;

    updateChart(requestsData);
}

function playAlert() {
    if (!alertPlayed) {
        document.getElementById("alertSound").play();
        alertPlayed = true;

        setTimeout(() => {
            alertPlayed = false;
        }, 3000);
    }
}

async function fetchAttackers() {
    const res = await fetch('/top-attackers');
    const data = await res.json();

    let output = "";

    data.forEach(item => {
        output += `<p>⚠️ ${item.ip} → ${item.requests} requests</p>`;
    });

    document.getElementById("attackers").innerHTML = output;
}

function updateChart(data) {
    const ctx = document.getElementById('chart').getContext('2d');

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.map((_, i) => i + 1),
            datasets: [{
                label: "Requests",
                data: data
            }]
        }
    });
}

function init() {
    fetchData();
    fetchAttackers();

    setInterval(() => {
        fetchData();
        fetchAttackers();
    }, 3000);
}