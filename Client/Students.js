const URL = 'https://vigilant-space-fiesta-xrw9qj4p95r63vxp-3000.app.github.dev';

let editUserId = null;

// CREATE or UPDATE
document.getElementById("studentForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const first_name = document.getElementById('first_name').value;
    const last_name = document.getElementById('last_name').value;
    const dob = document.getElementById('dob').value;
    const enrollment = document.getElementById('enrollment').value;
    const email = document.getElementById('email').value;
    // CREATE
    await fetch(`${URL}/students`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ first_name, last_name, dob, enrollment, email })
    });

    document.getElementById("studentForm").reset();
    getStudents();
});

async function getStudents() {
    const response = await fetch(`${URL}/students`);
    const students = await response.json();

    const table = document.getElementById("studentTable");
    table.innerHTML = "";

    students.forEach(student => {
        const row = `
            <tr>
                <td>${student.first_name}</td>
                <td>${student.last_name}</td>
                <td>${student.date_of_birth}</td>
                <td>${student.enrollment_date}</td>
                <td>${student.email}</td>
                <td>
                    <button class="btn btn-sm btn-warning" onclick="editUser(${student.student_id}, '${student.first_name}','${student.last_name}',${student.date_of_birth},${student.enrollment_date}, '${student.email}')">Edit</button>
                    <button class="btn btn-sm btn-danger" onclick="deleteUser(${student.student_id})">Delete</button>
                </td>
            </tr>
        `;
        table.innerHTML += row;
    });
}

window.onload=getStudents