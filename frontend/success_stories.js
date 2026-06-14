async function loadStories() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/success-stories"
        );

    const stories =
        await response.json();

    const container =
        document.getElementById(
            "storiesContainer"
        );

    container.innerHTML = "";

    stories.reverse().forEach(story => {

        container.innerHTML += `

<div class="card shadow mb-5">

<div class="card-body">

<h3>

📍 ${story.location}

</h3>

<p>

<b>Volunteer:</b>
${story.volunteer_name}

</p>

<div class="row">

<div class="col-md-6">

<h5>

Before

</h5>

<img
src="http://127.0.0.1:8000/${story.before_image}"
class="img-fluid rounded">

</div>

<div class="col-md-6">

<h5>

After

</h5>

<img
src="http://127.0.0.1:8000/${story.after_image}"
class="img-fluid rounded">

</div>

</div>

<hr>

<p>

<b>Feedback:</b>

${story.feedback}

</p>

<p>

<b>Date:</b>

${story.timestamp}

</p>

</div>

</div>

`;
    });

}

loadStories();