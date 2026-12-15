function calculateResult() {

    let m1 = document.getElementById("m1").value;
    let m2 = document.getElementById("m2").value;
    let m3 = document.getElementById("m3").value;

    if (m1 === "" || m2 === "" || m3 === "") {
        document.getElementById("result").innerHTML =
            "Please enter marks for all subjects.";
        return;
    }

    m1 = Number(m1);
    m2 = Number(m2);
    m3 = Number(m3);

    if ([m1, m2, m3].some(m => m < 0 || m > 100)) {
        document.getElementById("result").innerHTML =
            "Enter marks between 0 and 100.";
        return;
    }

    let total = m1 + m2 + m3;
    let percentage = total / 3;

    let grade;

    if (percentage >= 80) {
        grade = "A";
    } else if (percentage >= 70) {
        grade = "B";
    } else if (percentage >= 60) {
        grade = "C";
    } else if (percentage >= 50) {
        grade = "D";
    } else {
        grade = "F";
    }

    document.getElementById("result").innerHTML =
        "Total Marks: " + total + "/300<br>" +
        "Percentage: " + percentage.toFixed(2) + "%<br>" +
        "Grade: " + grade;
}