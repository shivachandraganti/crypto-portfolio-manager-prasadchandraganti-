// Close alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
});

// Format currency values
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

// Fetch coin price
async function getCoinPrice(coinName) {
    try {
        const response = await fetch(`/portfolio/api/price/${coinName}`);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching price:', error);
        return null;
    }
}

// Auto-refresh prices (optional)
// Uncomment to enable auto-refresh every 30 seconds
// setInterval(() => {
//     location.reload();
// }, 30000);
