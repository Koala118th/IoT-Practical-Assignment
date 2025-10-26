async function loadData() {
    const list = document.getElementById("dataList")

    try {
        const res = await fetch("http://127.0.0.1:5000/data")
        const data = await res.json()

        list.innerHTML = ""

        if (data.length === 0) {
            list.innerHTML = '<tr class="loading-row"><td colspan="4">No sensor data available</td></tr>'
            return
        }

        const lastTenRows = data.slice(-10)

        lastTenRows.forEach((row) => {
            const [id, soil_moist, air_moist, air_heat, timestamp] = row
            const tr = document.createElement("tr")

            // Calculate percentage for visual indicator
            const soilPercent = Math.min(100, Math.max(0, soil_moist))
            const airPercent = Math.min(100, Math.max(0, air_moist))

            tr.innerHTML = `
                <td>
                    <div class="sensor-value">
                        <span>${soil_moist}%</span>
                        <div class="value-bar" style="width: ${soilPercent * 0.6}px;"></div>
                    </div>
                </td>
                <td>
                    <div class="sensor-value">
                        <span>${air_moist}%</span>
                        <div class="value-bar" style="width: ${airPercent * 0.6}px;"></div>
                    </div>
                </td>
                <td><span>${air_heat}°C</span></td>
                <td><span>${timestamp}</span></td>
            `

            list.appendChild(tr)
        })
    } catch (error) {
        console.error("Error loading data:", error)
        list.innerHTML =
            '<tr class="loading-row"><td colspan="4">Error loading sensor data. Check your connection.</td></tr>'
    }
}

// Load data on page load
document.addEventListener("DOMContentLoaded", loadData)

setInterval(loadData, 10000)
