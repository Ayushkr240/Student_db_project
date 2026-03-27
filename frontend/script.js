
async function searchStudent() {
    const roll = document.getElementById("roll").value;
    const year = document.getElementById("year").value;
    const branch = document.getElementById("branch").value;

    const resultDiv = document.getElementById("result");

    // Show loader
    resultDiv.innerHTML = `<div class="loader"></div>`;

    let url = "";

    try {
        if (roll) {
            url = `http://127.0.0.1:8000/student/${roll}`;
        } else {
            url = `http://127.0.0.1:8000/students/search?year=${year}&branch=${branch}`;
        }

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();

        displayResult(data);

    } catch (error) {
        resultDiv.innerHTML = `<p style="color:red;">⚠️ Something went wrong!</p>`;
    }
}


function displayResult(data) {
    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "";

    if (!data || data.length === 0 || data.error) {
        resultDiv.innerHTML = "<p>No student found</p>";
        return;
    }

    if (!Array.isArray(data)) {
        data = [data];
    }

    data.forEach(student => {
        const card = `
            <div class="card">
                <h2>${student.name}</h2>
                <hr>
                <p><b>🎓 Roll No:</b> ${student.roll_no}</p>
                <p><b>📘 Branch:</b> ${student.branch}</p>
                <p><b>📅 Year:</b> ${student.year}</p>
                <p><b>📊 CGPA:</b> ${student.cgpa}</p>
                <p><b>📈 Attendance:</b> ${student.attendance}</p>
                <p><b>🩸 Blood Group:</b> ${student.blood_group}</p>
                <p><b>🏫 Clubs:</b> ${student.clubs}</p>
                <p><b>⭐ Position:</b> ${student.position}</p>
                <p><b>🏠 Address:</b> ${student.address}</p>
            </div>
        `;
        resultDiv.innerHTML += card;
    });


}