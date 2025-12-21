let cpuChart = null;
let memoryChart = null;
async function fetchMetrics(){
    try{
        const response = await fetch('http://127.0.0.1:8000/metrics');

        if(!response.ok){
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        const data = await response.json();

        console.log(data)

        const timestamps = data.map(item => item[0])
        const cpuData = data.map(item => item[1])
        const memoryData = data.map(item => item[2])

        console.log('CPU values:', cpuData)
        console.log('Memory values:', memoryData)

        if(!cpuChart){
            cpuChart = new Chart(document.getElementById('cpuChart'), {
                type: 'line',
                data: {
                    labels: timestamps,
                    datasets: [{
                        label: 'CPU Usage (%)',
                        data: cpuData,
                        borderColor: 'rgb(75,192,192)',
                        tension: 0.1
                    }]
                },
                options: {
                    scales:{
                        y: {
                            beginAtZero: true,
                            max: 100
                        }
                    }
                }
            });
        } 

        if(!memoryChart){
            memoryChart = new Chart(document.getElementById('memChart'), {
                type: 'line',
                data: {
                    labels: timestamps,
                    datasets: [{
                        label: 'Memory Usage (%)',
                        data: memoryData,
                        borderColor: 'rgb(75,192,192)',
                        tension: 0.1
                    }]
                },
                options: {
                    scales:{
                        y: {
                            beginAtZero: true,
                            max: 100
                        }
                    }
                }
            });
        }

        cpuChart.data.labels = timestamps;
        cpuChart.data.datasets[0].data = cpuData;
        cpuChart.update();

        memoryChart.data.labels = timestamps;
        memoryChart.data.datasets[0].data = memoryData;
        memoryChart.update();

    } catch (error) {
        console.error('Fetch error:', error.message);
    }
}

fetchMetrics();
setInterval(fetchMetrics, 10000);