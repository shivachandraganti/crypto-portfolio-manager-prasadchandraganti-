# Crypto Portfolio Manager

A Flask-based web application to manage and track your cryptocurrency portfolio with real-time price updates from CoinGecko API.

## Features

- **User Authentication**: Secure registration and login system
- **Portfolio Management**: Add, edit, and delete cryptocurrencies from your portfolio
- **Real-Time Prices**: Live cryptocurrency prices from CoinGecko API
- **Portfolio Dashboard**: View all holdings with current values
- **Responsive Design**: Works on desktop and mobile devices
- **Price Tracking**: Monitor purchase price vs current price

## Tech Stack

- **Backend**: Flask, Flask-SQLAlchemy, Flask-Login
- **Database**: SQLite
- **Frontend**: Bootstrap 5, HTML/CSS/JavaScript
- **API**: CoinGecko Free API

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Installation

### 1. Clone the repository (or navigate to project directory)

```bash
cd crypto_portfolio_manager
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up environment variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your SECRET_KEY
```

### 6. Create the database

```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 7. Run the application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

1. **Register**: Create a new account on the registration page
2. **Login**: Log in with your credentials
3. **Add Coins**: Click "Add Coin" to add cryptocurrencies to your portfolio
   - Use CoinGecko IDs like: `bitcoin`, `ethereum`, `ripple`, `cardano`, etc.
4. **View Dashboard**: Monitor your portfolio value and holdings
5. **Edit/Delete**: Update quantities or remove coins from your portfolio

## Project Structure

```
crypto_portfolio_manager/
├── app.py                 # Flask application factory
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── models/
│   ├── user.py          # User model
│   └── portfolio.py      # Portfolio model
├── routes/
│   ├── auth.py          # Authentication routes
│   └── portfolio_routes.py  # Portfolio management routes
├── templates/
│   ├── base.html        # Base template
│   ├── index.html       # Home page
│   ├── login.html       # Login page
│   ├── register.html    # Registration page
│   ├── dashboard.html   # Portfolio dashboard
│   ├── add_coin.html    # Add coin form
│   └── edit_coin.html   # Edit coin form
├── static/
│   ├── css/
│   │   └── style.css    # Application styles
│   ├── js/
│   │   └── script.js    # JavaScript functionality
│   └── images/
├── utils/
│   ├── crypto_api.py    # CoinGecko API integration
│   └── helpers.py       # Helper functions
└── instance/            # Instance folder (created at runtime)
```

## Popular Cryptocurrencies (CoinGecko IDs)

- `bitcoin` - Bitcoin
- `ethereum` - Ethereum
- `ripple` - XRP
- `cardano` - Cardano
- `litecoin` - Litecoin
- `polkadot` - Polkadot
- `dogecoin` - Dogecoin
- `solana` - Solana
- `uniswap` - Uniswap

See the full list at: https://api.coingecko.com/api/v3/coins/list

## API Reference

### CoinGecko Free API

The application uses the free CoinGecko API for cryptocurrency prices:

```
https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd
```

No API key required for free tier.

## Security Considerations

- **Passwords**: Hashed using Werkzeug security
- **Sessions**: Secure cookies with HTTPOnly flag
- **CSRF**: Flask-WTF protection (add to forms)
- **Production**: Change `SECRET_KEY` and enable `SESSION_COOKIE_SECURE`

## Future Enhancements

- [ ] Portfolio analytics and charts
- [ ] Price alerts and notifications
- [ ] Export portfolio data (CSV/PDF)
- [ ] Multiple portfolio support
- [ ] Price history and performance metrics
- [ ] Dark mode
- [ ] Email verification
- [ ] Two-factor authentication
- [ ] API documentation

## Troubleshooting

### Database Issues
```bash
# Delete the database and recreate
rm instance/database.db
python app.py
```

### Import Errors
```bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Port Already in Use
```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

## Contributing

Feel free to fork, modify, and improve this project!

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please create an issue in the repository.

## Disclaimer

This application is for educational and personal use only. Cryptocurrency markets are volatile. Always do your own research before investing.
