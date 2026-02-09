document.addEventListener("DOMContentLoaded", () => {
    highlight(300);
    runPagination();
    loadPerf();
});

/* -------------------------
   TABLE RENDER
--------------------------*/
function renderTable(rows) {
    const body = document.querySelector("#dataTable tbody");
    body.innerHTML = "";

    if (!rows || rows.length === 0) {
        body.innerHTML =
            "<tr><td class='text-center text-muted'>No data</td></tr>";
        return;
    }

    rows.forEach(r => {
        body.innerHTML += `
            <tr>
                <td>${r.name}</td>
            </tr>`;
    });
}

/* -------------------------
   CORE RUNNER
--------------------------*/
function run(endpoint) {
    const start = performance.now();

    fetch(endpoint)
        .then(r => r.json())
        .then(data => {
            renderTable(data.rows || []);

            const end = performance.now();

            document.getElementById("resultInfo").innerText =
                `Server: ${data.server_time}s | Client: ${((end - start) / 1000).toFixed(2)}s
                 | ${data.reason}`;
        });
}

/* -------------------------
   ACTIONS
--------------------------*/
function runNoPagination() {
    run("/api/no-pagination/");
}

function runPagination() {
    run("/api/pagination/");
}

function runSearch() {
    const q = document.getElementById("searchBox").value.trim();
    if (!q) return;
    run(`/api/search/?q=${encodeURIComponent(q)}`);
}

/* -------------------------
   PERFORMANCE LOG
--------------------------*/
function loadPerf() {
    fetch("/api/performance/")
        .then(r => r.json())
        .then(rows => {
            const t = document.getElementById("perfTable");
            t.innerHTML = "";
            rows.forEach(r => {
                t.innerHTML += `
                    <tr>
                        <td>${r.action_type}</td>
                        <td>${r.rows_affected}</td>
                        <td>${r.server_time}</td>
                        <td>${r.description}</td>
                    </tr>`;
            });
        });
}

/* -------------------------
   DATASET SEED
--------------------------*/

function seed(size) {
    if (!confirm(`Seed ${size.toLocaleString()} rows? This will reset data.`)) return;

    fetch("/api/seed/", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: `size=${size}`,
    })
        .then(r => r.json())
        .then(data => {
            alert(`${data.message} (took ${data.time}s)`);

            highlight(size);

            // 👇 reload table using new dataset
            runPagination();

            loadPerf();
        });
}




function highlight(size) {
    ["300", "3000", "300k"].forEach(id => {
        const btn = document.getElementById("btn" + id);
        if (btn) btn.classList.remove("active");
    });

    if (size === 300) btn300.classList.add("active");
    if (size === 3000) btn3000.classList.add("active");
    if (size === 300000) btn300k.classList.add("active");

    document.getElementById("datasetStatus").innerText =
        `Currently testing with ${size.toLocaleString()} rows`;
}


document.getElementById("datasetCount").innerText =
    data.total.toLocaleString();
