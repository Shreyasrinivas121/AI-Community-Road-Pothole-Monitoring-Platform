 async function loadStats() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/stats"
        );

    const data =
        await response.json();

    document.getElementById(
        "imagesCount"
    ).innerText =
        data.total_images;

    document.getElementById(
        "potholeCount"
    ).innerText =
        data.total_potholes;

    document.getElementById(
        "avgCount"
    ).innerText =
        data.average_potholes;
}


async function loadSeverityChart() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/severity-stats"
        );

    const data =
        await response.json();

    const ctx =
        document.getElementById(
            "severityChart"
        );

    new Chart(ctx, {

        type: "pie",

        data: {

            labels: [
                "Low",
                "Medium",
                "High"
            ],

            datasets: [{
                data: [
                    data.low,
                    data.medium,
                    data.high
                ]
            }]
        }
    });
}

loadStats();
loadSeverityChart();

async function loadAdminStats() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/admin-stats"
        );

    const data =
        await response.json();

    document
        .getElementById(
            "avgScore"
        )
        .innerText =
        data.average_score;

    document
        .getElementById(
            "criticalRoads"
        )
        .innerText =
        data.critical_roads;
}

loadAdminStats();