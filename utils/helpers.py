from datetime import datetime

def format_currency(amount):
    """Format amount as USD currency"""
    return f"${amount:,.2f}"

def format_percentage(value, total):
    """Calculate percentage of total"""
    if total == 0:
        return 0
    return (value / total) * 100

def get_price_change(current_price, purchase_price):
    """Calculate price change percentage"""
    if purchase_price == 0:
        return 0
    return ((current_price - purchase_price) / purchase_price) * 100

def calculate_portfolio_stats(portfolio_data):
    """Calculate portfolio statistics"""
    total_value = sum(p['current_value'] for p in portfolio_data)
    total_invested = sum(p['quantity'] * p['purchase_price'] for p in portfolio_data)
    
    return {
        'total_value': total_value,
        'total_invested': total_invested,
        'total_gain_loss': total_value - total_invested,
        'gain_loss_percentage': get_price_change(total_value, total_invested) if total_invested > 0 else 0
    }
