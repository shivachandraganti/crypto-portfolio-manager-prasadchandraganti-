## Quick Start Guide - Crypto Portfolio Manager

### 1. Activate Virtual Environment
```bash
# Navigate to project directory
cd c:\Users\shiva\OneDrive\Desktop\crypto_portfolio_manager

# Activate virtual environment
venv\Scripts\activate
```

### 2. Run the Application
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

### 3. Open in Browser
Go to: http://localhost:5000

### 4. Register an Account
- Click "Register"
- Enter username, email, and password (min 6 characters)
- Click "Register"

### 5. Login
- Click "Login"
- Enter your credentials
- Click "Login"

### 6. Add Your First Cryptocurrency
- Click "Add Coin" button
- Enter cryptocurrency name (use CoinGecko ID like "bitcoin")
- Enter quantity (e.g., 0.5)
- Enter purchase price (e.g., 45000)
- Click "Add to Portfolio"

### 7. View Your Dashboard
- Click "Dashboard" to see your portfolio
- Shows total value, holdings, and details
- Click "Edit" to modify quantities
- Click "Delete" to remove coins

### Common CoinGecko Cryptocurrency IDs:

| Cryptocurrency | ID |
|---|---|
| Bitcoin | bitcoin |
| Ethereum | ethereum |
| Ripple | ripple |
| Cardano | cardano |
| Litecoin | litecoin |
| Polkadot | polkadot |
| Dogecoin | dogecoin |
| Solana | solana |
| Uniswap | uniswap |
| Chainlink | chainlink |

### Features Available:

- [x] User registration & login
- [x] Add cryptocurrencies to portfolio
- [x] Edit coin quantities and prices
- [x] Delete coins from portfolio
- [x] Real-time price updates from CoinGecko
- [x] Portfolio dashboard with statistics
- [x] Responsive mobile-friendly design
- [x] Secure password storage

### Troubleshooting:

**Port 5000 already in use?**
```bash
# Edit app.py, change the last line to:
app.run(debug=True, port=5001)
```

**Database locked?**
```bash
# Delete and recreate:
rm instance/database.db
python app.py
```

**Module not found?**
```bash
# Reinstall dependencies:
pip install -r requirements.txt
```

### Tips:

- The app fetches live prices from CoinGecko (free, no API key needed)
- Your data is stored locally in SQLite (instance/database.db)
- You can run this offline after loading prices once
- Use decimal format for quantities (e.g., 0.25 for fractional coins)

### Stop the Application:
Press `Ctrl+C` in the terminal

That's it! You're ready to track your crypto portfolio!
