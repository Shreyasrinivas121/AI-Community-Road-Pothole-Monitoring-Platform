 async function loadHistory() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/history"
        );

    const data =
        await response.json();

    let rows = "";

    data.reverse().forEach(item => {

        if (
            item.original_image &&
            item.output_image
        ) {

            rows += `

<tr>

<td>
<img
src="http://127.0.0.1:8000/${item.original_image}"
width="200"
class="img-thumbnail">
</td>

<td>
<img
src="http://127.0.0.1:8000/${item.output_image}"
width="200"
class="img-thumbnail">
</td>

<td>
${item.location || "Not Available"}
</td>

<td>${item.pothole_count || 0}</td>

<td>${item.severity || "N/A"}</td>

<td>${item.health_score || "N/A"}</td>

<td>${item.road_condition || "N/A"}</td>

<td>${item.timestamp || "N/A"}</td>

<td>

<div class="d-grid gap-2">

<a
class="btn btn-success"
href="http://127.0.0.1:8000/report/${item.image_name}"
target="_blank">

📄 PDF

</a>

<a
class="btn btn-primary"
href="volunteer_form.html?location=${encodeURIComponent(item.location || '')}&image_name=${encodeURIComponent(item.image_name || '')}">

🤝 Want To Help

</a>

<button
class="btn btn-danger"
onclick="deleteImage('${item.image_name}')">

🗑 Delete

</button>

</div>

</td>

</tr>

`;
        }

    });

    document
        .getElementById(
            "historyTable"
        )
        .innerHTML = rows;
}

loadHistory();

async function deleteImage(imageName) {

    if(
        !confirm(
            "Delete this record?"
        )
    ) {
        return;
    }

    await fetch(
        `http://127.0.0.1:8000/delete-image/${imageName}`,
        {
            method: "DELETE"
        }
    );

    loadHistory();
}