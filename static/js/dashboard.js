document.addEventListener("DOMContentLoaded", function () {

    const approved = parseInt(
        document.getElementById("approvedCount").value
    );

    const pending = parseInt(
        document.getElementById("pendingCount").value
    );

    const rejected = parseInt(
        document.getElementById("rejectedCount").value
    );

    // ==========================
    // Bar Chart
    // ==========================

    new Chart(

        document.getElementById("statusChart"),

        {

            type: "bar",

            data: {

                labels: [
                    "Approved",
                    "Pending",
                    "Rejected"
                ],

                datasets: [{

                    label: "Invoices",

                    data: [
                        approved,
                        pending,
                        rejected
                    ],

                    backgroundColor: [

                        "#198754",
                        "#ffc107",
                        "#dc3545"

                    ],

                    borderRadius: 8

                }]

            },

            options: {

                responsive: true,

                plugins: {

                    legend: {

                        display: false

                    }

                }

            }

        }

    );

    // ==========================
    // Doughnut Chart
    // ==========================

    new Chart(

        document.getElementById("pieChart"),

        {

            type: "doughnut",

            data: {

                labels: [

                    "Approved",

                    "Pending",

                    "Rejected"

                ],

                datasets: [{

                    data: [

                        approved,

                        pending,

                        rejected

                    ],

                    backgroundColor: [

                        "#198754",

                        "#ffc107",

                        "#dc3545"

                    ]

                }]

            }

        }

    );

});