document.addEventListener('DOMContentLoaded', function() {
    fetch('/api/data')
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                console.error('Error fetching data:', data.error);
                return;
            }
            
            // Process data for Chart.js
            // Group by date and calculate average unemployment rate
            const dateMap = new Map();
            data.forEach(row => {
                const date = row['Date'];
                const rate = row['Estimated Unemployment Rate (%)'];
                if (dateMap.has(date)) {
                    dateMap.get(date).push(rate);
                } else {
                    dateMap.set(date, [rate]);
                }
            });
            
            const labels = Array.from(dateMap.keys()).sort();
            const values = labels.map(date => {
                const rates = dateMap.get(date);
                return rates.reduce((a, b) => a + b, 0) / rates.length;
            });
            
            const ctx = document.getElementById('unemploymentChart').getContext('2d');
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [{
                        label: 'Average Unemployment Rate (%)',
                        data: values,
                        borderColor: '#bb86fc',
                        backgroundColor: 'rgba(187, 134, 252, 0.2)',
                        borderWidth: 2,
                        fill: true
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            labels: {
                                color: '#e0e0e0'
                            }
                        }
                    },
                    scales: {
                        x: {
                            ticks: { color: '#e0e0e0' },
                            grid: { color: '#333' }
                        },
                        y: {
                            ticks: { color: '#e0e0e0' },
                            grid: { color: '#333' }
                        }
                    }
                }
            });
        })
        .catch(error => console.error('Error:', error));
});
