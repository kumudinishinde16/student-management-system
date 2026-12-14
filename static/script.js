
async function submitData() {

    let name = document.getElementById("name").value.trim();

    let branch = document.getElementById("branch").value.trim();

    let result = document.getElementById("result");

    // Check empty fields
    if (name === "" || branch === "") {

        result.textContent = "Please fill all fields!";

        result.style.color = "red";

        return;
    }

    // Send data to Flask
    let response = await fetch("/submit", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            name: name,
            branch: branch
        })

    });

    let data = await response.json();

    result.textContent = data.message;

    result.style.color = response.ok ? "green" : "red";

}


async function getStudents() {

    let response = await fetch("/students");
    let students = await response.json();

    let list = document.getElementById("studentList");

    list.innerHTML = "";

    students.forEach(function(student) {

        let item = document.createElement("li");

        item.textContent =
            "ID: " + student[0] +
            " | Name: " + student[1] +
            " | Branch: " + student[2] + " ";

        let deleteBtn = document.createElement("button");

        deleteBtn.textContent = "Delete";

        deleteBtn.onclick = function() {
            deleteStudent(student[0]);
        };

        item.appendChild(deleteBtn);
        list.appendChild(item);

    });
}


// Delete student
async function deleteStudent(id) {

    let response = await fetch("/delete/" + id, {
        method: "DELETE"
    });

    let result = await response.json();

    alert(result.message);

    getStudents();
}
