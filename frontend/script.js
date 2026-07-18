// ==========================================================
// AI Powered Defect Analysis System
// script.js
// Milestone 2
// ==========================================================

// ==========================================================
// Get HTML Elements
// ==========================================================

const bugForm = document.getElementById("bugForm");
const loading = document.getElementById("loading");
const message = document.getElementById("message");
const results = document.getElementById("results");
const historyTable = document.getElementById("historyTable");
const bugCount = document.getElementById("bugCount");

// Dashboard Counter
let totalBugs = 120;

// ==========================================================
// Submit Bug Form
// ==========================================================

bugForm.addEventListener("submit", async function (e) {

    e.preventDefault();

    // Show Loading

    loading.style.display = "block";

    // Clear Previous Output

    message.innerHTML = "";

    results.innerHTML = "";

    // ======================================================
    // Collect Form Data
    // ======================================================

    const formData = new FormData();

    formData.append(
        "bug_title",
        document.getElementById("title").value
    );

    formData.append(
        "bug_description",
        document.getElementById("description").value
    );

    formData.append(
        "bug_report",
        document.getElementById("bugReport").files[0]
    );

    formData.append(
        "log_file",
        document.getElementById("logFile").files[0]
    );

    formData.append(
        "stack_trace",
        document.getElementById("stackTrace").files[0]
    );

    try {

        // ==================================================
        // Send Request to FastAPI
        // ==================================================

        const response = await fetch(

            "http://127.0.0.1:8000/upload",

            {

                method: "POST",

                body: formData

            }

        );

        if (!response.ok) {

            throw new Error("Backend Server Error");

        }

        // ==================================================
        // Receive JSON
        // ==================================================

        const data = await response.json();

        loading.style.display = "none";

        totalBugs++;

        if (bugCount) {

            bugCount.innerHTML = totalBugs;

        }

        // ==================================================
        // Success Message
        // ==================================================

        message.innerHTML = `

        <div style="
            background:#d4edda;
            color:#155724;
            padding:18px;
            border-radius:10px;
            font-size:18px;
            font-weight:bold;
            margin-bottom:20px;
        ">

            ✅ ${data.message}

        </div>

        `;

        // ==================================================
        // Continue in Part 2
        // Build AI Defect Analysis Report
        // ==================================================
                // ==================================================
        // Generate AI Defect Analysis Report
        // ==================================================

        let report = `

        <div class="result">

            <h2>🤖 AI Defect Analysis Report</h2>

            <hr>

            <h3>🐞 Bug Summary</h3>

            <p>${data.bug_summary}</p>

            <h3>⚠ Errors Detected</h3>

            <ul>

                ${data.errors_detected.map(error =>
                    `<li>✔ ${error}</li>`
                ).join("")}

            </ul>

            <hr>

            <h2>🎯 Triage Agent Analysis</h2>

            <table style="width:100%;margin-top:10px">

                <tr>
                    <td><b>Severity</b></td>
                    <td>${data.ai_prediction.severity}</td>
                </tr>

                <tr>
                    <td><b>Priority</b></td>
                    <td>${data.ai_prediction.priority}</td>
                </tr>

                <tr>
                    <td><b>Confidence</b></td>
                    <td>${data.ai_prediction.confidence}</td>
                </tr>

                <tr>
                    <td><b>Affected Component</b></td>
                    <td>${data.affected_component}</td>
                </tr>

            </table>

            <p>

            <b>Reasoning :</b>

            ${data.reasoning}

            </p>

            <hr>

            <h2>📄 Log Analysis Agent</h2>

            <table style="width:100%;margin-top:10px">

                <tr>

                    <td><b>Exception Type</b></td>

                    <td>${data.exception_type}</td>

                </tr>

                <tr>

                    <td><b>Failure Point</b></td>

                    <td>${data.failure_point}</td>

                </tr>

                <tr>

                    <td><b>Affected Code Path</b></td>

                    <td>${data.affected_code_path}</td>

                </tr>

                <tr>

                    <td><b>Error Category</b></td>

                    <td>${data.error_category}</td>

                </tr>

            </table>

            <hr>

            <h2>🔍 Root Cause Analysis</h2>

            <ul>

                ${data.root_cause.map(cause =>
                    `<li>${cause}</li>`
                ).join("")}

            </ul>

            <hr>

            <h2>📊 AI Prediction</h2>

            <table style="width:100%;margin-top:10px">

                <tr>

                    <td><b>Risk Level</b></td>

                    <td>${data.ai_prediction.risk_level}</td>

                </tr>

                <tr>

                    <td><b>Estimated Fix Time</b></td>

                    <td>${data.ai_prediction.estimated_fix_time}</td>

                </tr>

            </table>

            <hr>

            <h2>🛠 AI Suggested Resolution</h2>

            <ol>

                ${data.recommended_solution.map(solution =>
                    `<li>${solution}</li>`
                ).join("")}

            </ol>

            <hr>

            <h2>📂 Uploaded Files</h2>

            <ul>

                ${data.uploaded_files.map(file =>
                    `<li>📄 ${file}</li>`
                ).join("")}

            </ul>

            <hr>

            <h2>🔎 Top Similar Historical Bugs</h2>
        `;

        data.similar_bugs.forEach((bug) => {

            report += `

                <div class="result">

                    <h4>${bug.similarity}% Match</h4>

                    <p>${bug.bug}</p>

                </div>

            `;

        });

        report += `
        </div>
        `;

        results.innerHTML = report;

        // ==========================================
        // Continue in Part 3
        // ==========================================
                // ==================================================
        // Add Latest Bug to History Table
        // ==================================================

        if (historyTable) {

            const newRow = document.createElement("tr");

            newRow.innerHTML = `

                <td>#${1000 + totalBugs}</td>

                <td>${document.getElementById("title").value}</td>

                <td>${data.ai_prediction.priority}</td>

                <td>

                    <span class="status open">

                        Open

                    </span>

                </td>

            `;

            historyTable.prepend(newRow);

        }

        // ==================================================
        // Reset Form
        // ==================================================

        bugForm.reset();

    }

    // ==================================================
    // Error Handling
    // ==================================================

    catch (error) {

        console.error(error);

        loading.style.display = "none";

        message.innerHTML = `

        <div style="
            background:#fdecea;
            color:#b71c1c;
            padding:18px;
            border-radius:10px;
            font-size:18px;
            font-weight:bold;
        ">

            ❌ Failed to connect to the backend server.

            <br><br>

            Please make sure FastAPI is running on

            <br>

            <b>http://127.0.0.1:8000</b>

            <br><br>

            Error :

            ${error.message}

        </div>

        `;

    }

});

// ==========================================================
// Helper Functions
// ==========================================================

function updateDashboard(count) {

    if (bugCount) {

        bugCount.innerHTML = count;

    }

}

function clearResults() {

    if (results) {

        results.innerHTML = "";

    }

    if (message) {

        message.innerHTML = "";

    }

}

console.log("AI Powered Defect Analysis System Loaded Successfully");