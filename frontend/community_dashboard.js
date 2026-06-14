async function loadStats() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/community-stats"
        );

    const data =
        await response.json();

    document
    .getElementById(
        "volunteers"
    )
    .innerText =
    data.volunteers;

    document
    .getElementById(
        "stories"
    )
    .innerText =
    data.stories;

    document
    .getElementById(
        "roads"
    )
    .innerText =
    data.roads_improved;
}

loadStats();