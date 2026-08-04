document.addEventListener("DOMContentLoaded", function () {

    const selectAll = document.getElementById("selectAll");

    if (selectAll) {

        selectAll.addEventListener("change", function () {

            document
                .querySelectorAll(".invoiceCheckbox")
                .forEach(cb => {

                    cb.checked = this.checked;

                });

        });

    }

    const btn = document.getElementById("downloadSelected");

    if (btn) {

        btn.addEventListener("click", function () {

            let invoices = [];

            document
                .querySelectorAll(".invoiceCheckbox:checked")
                .forEach(cb => {

                    invoices.push(cb.value);

                });

            if (invoices.length === 0) {

                alert("Please select at least one invoice.");

                return;

            }

            fetch("/download-selected", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    invoices: invoices
                })

            })

            .then(res => res.json())

            .then(data => {

                if (data.success) {

                    window.location = data.download_url;

                }
                else {

                    alert(data.message);

                }

            });

        });

    }

});