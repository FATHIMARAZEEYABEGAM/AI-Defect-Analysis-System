const data = await response.json();

document.getElementById("message").innerHTML =
    "<h3>Bug Submitted Successfully!</h3>";

let html = "<h2>Top Similar Bugs</h2>";

data.similar_bugs.forEach((bug) => {

    html += `
    <div class="result">
        <h3>${bug.similarity}% Match</h3>
        <p>${bug.bug}</p>
    </div>
    `;

});

document.getElementById("message").innerHTML += html;