## Crypto Portfolio Manager - Setup Complete

Your Flask crypto portfolio manager application is now fully configured and ready to use!

### What Has Been Set Up:

#### 1. **Core Application Files**
- `app.py` - Main Flask application with proper factory pattern
- `config.py` - Configuration management for development/production
- `requirements.txt` - All dependencies installed

#### 2. **Database Models**
- `models/user.py` - User authentication model with password hashing
- `models/portfolio.py` - Portfolio model for tracking crypto holdings

#### 3. **Authentication System**
- User registration with validation
- Secure login/logout with Flask-Login
- Password hashing with Werkzeug
- Session management

#### 4. **Portfolio Routes**
- Dashboard - View all holdings with real-time prices
- Add Coin - Add new cryptocurrencies to portfolio
- Edit Coin - Update quantity and purchase price
- Delete Coin - Remove coins from portfolio
- API endpoint for price lookups

#### 5. **Frontend Templates** (Bootstrap 5 based)
- `base.html` - Navigation and layout
- `index.html` - Home page with features overview
- `login.html` - User login form
- `register.html` - User registration form
- `dashboard.html` - Portfolio dashboard with holdings table
- `add_coin.html` - Form to add new coins
- `edit_coin.html` - Form to edit coin holdings

#### 6. **Static Assets**
- `css/style.css` - Professional styling with Bootstrap integration
- `js/script.js` - Interactive features and utilities

#### 7. **Utility Functions**
- `utils/crypto_api.py` - CoinGecko API integration
- `utils/helpers.py` - Helper functions for calculations and formatting

### Installation & Running:

#### First Time Setup (Already Done):
```bash
cd crypto_portfolio_manager
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

#### Running the Application:
```bash
cd crypto_portfolio_manager
venv\Scripts\activate  # Windows
python app.py
```

Then open your browser to: **http://localhost:5000**

### Features Ready to Use:

1. **User System**
   - Create account with username, email, password
   - Login with credentials
   - Secure session management
   - Logout functionality

2. **Portfolio Management**
   - Add cryptocurrencies (Bitcoin, Ethereum, etc.)
   - Track quantity and purchase price
   - Real-time price updates from CoinGecko
   - Edit holdings anytime
   - Delete coins from portfolio
   - View total portfolio value

3. **Dashboard**
   - Total portfolio value in USD
   - Number of holdings
   - Table with all coins and their details
   - Current price vs purchase price tracking
   - Edit/Delete buttons for each holding

### Supported Cryptocurrencies:

Use CoinGecko IDs for any cryptocurrency:
- `bitcoin` - Bitcoin
- `ethereum` - Ethereum  
- `ripple` - XRP
- `cardano` - Cardano
- `litecoin` - Litecoin
- `solana` - Solana
- `dogecoin` - Dogecoin
- ... and thousands more!

Full list: https://api.coingecko.com/api/v3/coins/list

### Database:

- Uses SQLite (no setup required)
- Located at: `instance/database.db`
- Automatically created on first run
- Tables: `user` and `portfolio`

### Environment Variables:

Create a `.env` file (or rename `.env.example`):
```
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True
```

### Project Structure:

```
crypto_portfolio_manager/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── models/
│   ├── user.py
│   └── portfolio.py
├── routes/
│   ├── auth.py
│   └── portfolio_routes.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── add_coin.html
│   └── edit_coin.html
├── static/
│   ├── css/style.css
│   ├── js/script.js
│   └── images/
├── utils/
│   ├── crypto_api.py
│   └── helpers.py
└── instance/
    └── database.db
```

### Next Steps:

1. Start the application: `python app.py`
2. Register a new account
3. Add your first cryptocurrency
4. Monitor your portfolio!

### Tips:

- The app uses the free CoinGecko API (no API key needed)
- Prices update dynamically when you visit the dashboard
- Responsive design works on mobile devices
- All data is stored locally in SQLite

### Troubleshooting:

**Port Already in Use:**
Edit app.py and change: `app.run(debug=True, port=5001)`

**Database Issues:**
Delete `instance/database.db` and restart the app

**Import Errors:**
Ensure virtual environment is activated and requirements installed

### Security Note:

This is a development build. For production:
- Change SECRET_KEY in .env
- Set SESSION_COOKIE_SECURE = True
- Use proper SSL/HTTPS
- Add CSRF protection to forms
- Implement proper logging
- Use a production database (PostgreSQL)

Enjoy managing your crypto portfolio!
