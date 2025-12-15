from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db
from models.portfolio import Portfolio
from utils.crypto_api import get_price, get_prices
import io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flask import send_file

portfolio_bp = Blueprint("portfolio", __name__, url_prefix="/portfolio")


@portfolio_bp.route("/dashboard")
@login_required
def dashboard():
    portfolios = Portfolio.query.filter_by(user_id=current_user.id).all()

    portfolio_data = []
    total_value = 0.0

    # batch fetch prices for all coins in the portfolio
    coin_ids = list({(p.coin_name or '').lower().strip() for p in portfolios if p.coin_name})
    price_map = get_prices(coin_ids) if coin_ids else {}

    for p in portfolios:
        coin_id = (p.coin_name or '').lower().strip()
        try:
            current_price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            current_price = 0.0

        current_value = current_price * (p.quantity or 0)
        total_value += current_value

        portfolio_data.append(
            type('P', (), {
                'id': p.id,
                'coin_name': p.coin_name,
                'quantity': p.quantity,
                'purchase_price': p.purchase_price,
                'current_price': current_price,
                'current_value': current_value
            })
        )

    # Calculate total invested and growth AFTER the loop
    total_invested = sum(p.purchase_price * p.quantity for p in portfolios)
    growth = total_value - total_invested
    growth_percentage = ((growth / total_invested) * 100) if total_invested > 0 else 0

    return render_template("dashboard.html", portfolio_data=portfolio_data, total_value=total_value, 
                       total_invested=total_invested, growth=growth, growth_percentage=growth_percentage)


@portfolio_bp.route('/chart/value.png')
@login_required
def value_chart():
    # Show current prices for a fixed set of popular coins so user can compare
    # Use a fixed set of 5 popular coins for a clean, comparable chart
    fixed_coins = ['bitcoin', 'ethereum', 'solana', 'cardano', 'litecoin']
    labels = []
    values = []

    price_map = get_prices(fixed_coins)
    for coin_id in fixed_coins:
        try:
            price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            price = 0.0
        labels.append(f"{coin_id.capitalize()} (${price:,.2f})")
        values.append(price)

    fig, ax = plt.subplots(figsize=(6, 6))
    if sum(values) <= 0:
        ax.text(0.5, 0.5, 'No Price Data', ha='center', va='center')
        ax.axis('off')
    else:
        explode = [0.05] * len(values)
        ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=140, explode=explode)
        ax.set_title('Current Prices (sample coins)')

    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@portfolio_bp.route('/chart/value_bar.png')
@login_required
def value_bar():
    # Bar chart for current prices of the fixed coin set
    fixed_coins = ['bitcoin', 'ethereum', 'solana', 'cardano', 'litecoin']
    labels = []
    values = []

    price_map = get_prices(fixed_coins)
    for coin_id in fixed_coins:
        try:
            price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            price = 0.0
        labels.append(coin_id.capitalize())
        values.append(price)

    # Use explicit x positions so labels align correctly and all bars show
    x = list(range(len(labels)))
    fig, ax = plt.subplots(figsize=(8, 8))
    if all(v == 0 for v in values):
        ax.text(0.5, 0.5, 'No Price Data', ha='center', va='center')
        ax.axis('off')
    else:
        ax.bar(x, values, color='tab:blue')
        ax.set_title('Current Prices (USD)')
        ax.set_ylabel('USD')
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=35, ha='right')
        try:
            import matplotlib.ticker as mtick
             
            ax.yaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}'))
        except Exception:
            pass

    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@portfolio_bp.route('/chart/value_bar_log.png')
@login_required
def value_bar_log():
    # Log-scale bar chart for current prices (helps see small coins alongside BTC)
    fixed_coins = ['bitcoin', 'ethereum', 'solana', 'cardano', 'litecoin']
    labels = []
    values = []

    price_map = get_prices(fixed_coins)
    for coin_id in fixed_coins:
        try:
            price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            price = 0.0
        labels.append(coin_id.capitalize())
        values.append(price if price > 0 else 0.000001)  # avoid zeros for log scale

    x = list(range(len(labels)))
    fig, ax = plt.subplots(figsize=(8, 8))
    if all(v <= 0 for v in values):
        ax.text(0.5, 0.5, 'No Price Data', ha='center', va='center')
        ax.axis('off')
    else:
        ax.bar(x, values, color='tab:purple')
        ax.set_yscale('log')
        ax.set_title('Current Prices (log scale)')
        ax.set_ylabel('USD (log)')
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=35, ha='right')

    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@portfolio_bp.route('/chart/value_bar_norm.png')
@login_required
def value_bar_norm():
    # Normalized bar chart: prices scaled 0..1 (or 0..100) so small coins are visible
    fixed_coins = ['bitcoin', 'ethereum', 'solana', 'cardano', 'litecoin']
    labels = []
    prices = []

    price_map = get_prices(fixed_coins)
    for coin_id in fixed_coins:
        try:
            price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            price = 0.0
        labels.append(coin_id.capitalize())
        prices.append(price)

    if prices and max(prices) > 0:
        max_p = max(prices)
        values = [(p / max_p) * 100.0 for p in prices]  # percent of max
    else:
        values = [0 for _ in prices]

    x = list(range(len(labels)))
    fig, ax = plt.subplots(figsize=(8, 8))
    if all(v == 0 for v in values):
        ax.text(0.5, 0.5, 'No Price Data', ha='center', va='center')
        ax.axis('off')
    else:
        bars = ax.bar(x, values, color='tab:orange')
        ax.set_title('Prices Normalized (percent of max)')
        ax.set_ylabel('Percent of max (%)')
        ax.set_xticks(x)
        ax.set_xticklabels([f"{lab}\n(${price:,.2f})" for lab, price in zip(labels, prices)], rotation=35, ha='right')

    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@portfolio_bp.route('/chart/roi_bar.png')
@login_required
def roi_bar():
    # Bar chart for ROI per coin (aggregated across user's portfolio)
    portfolios = Portfolio.query.filter_by(user_id=current_user.id).all()
    if not portfolios:
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.text(0.5, 0.5, 'No ROI Data', ha='center', va='center')
        ax.axis('off')
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return send_file(buf, mimetype='image/png')

    # batch fetch prices for portfolio coins
    coin_ids = list({(p.coin_name or '').lower().strip() for p in portfolios if p.coin_name})
    price_map = get_prices(coin_ids) if coin_ids else {}

    agg_roi = {}
    for p in portfolios:
        coin_id = (p.coin_name or '').lower().strip()
        try:
            current_price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            current_price = 0.0
        invested = p.purchase_price * p.quantity
        current_value = current_price * p.quantity
        roi = current_value - invested
        agg_roi[p.coin_name] = agg_roi.get(p.coin_name, 0) + roi

    labels = list(agg_roi.keys())
    values = [agg_roi[l] for l in labels]
    colors = ['#2ca02c' if v >= 0 else '#d62728' for v in values]

    fig, ax = plt.subplots(figsize=(8, 8))
    if sum(abs(v) for v in values) <= 0:
        ax.text(0.5, 0.5, 'No ROI Data', ha='center', va='center')
        ax.axis('off')
    else:
        ax.bar(labels, values, color=colors)
        ax.set_title('ROI by Coin (USD)')
        ax.axhline(0, color='black', linewidth=0.8)
        ax.set_ylabel('USD')
        ax.set_xticklabels(labels, rotation=35, ha='right')

    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@portfolio_bp.route('/chart/roi.png')
@login_required
def roi_chart():
    portfolios = Portfolio.query.filter_by(user_id=current_user.id).all()
    if not portfolios:
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.text(0.5, 0.5, 'No Data', ha='center', va='center')
        ax.axis('off')
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        return send_file(buf, mimetype='image/png')

    # batch fetch prices for portfolio coins
    coin_ids = list({(p.coin_name or '').lower().strip() for p in portfolios if p.coin_name})
    price_map = get_prices(coin_ids) if coin_ids else {}

    agg_roi = {}
    for p in portfolios:
        coin_id = (p.coin_name or '').lower().strip()
        try:
            current_price = float((price_map.get(coin_id, {}) or {}).get('usd', 0) or 0)
        except Exception:
            current_price = 0.0
        invested = p.purchase_price * p.quantity
        current_value = current_price * p.quantity
        roi = current_value - invested
        agg_roi[p.coin_name] = agg_roi.get(p.coin_name, 0) + roi

    labels = list(agg_roi.keys())
    sizes = [abs(v) for v in agg_roi.values()]

    fig, ax = plt.subplots(figsize=(6, 6))
    if sum(sizes) <= 0:
        ax.text(0.5, 0.5, 'No ROI Data', ha='center', va='Center')
        ax.axis('off')
    else:
        explode = [0.03] * len(sizes)
        ax.pie(sizes, labels=[f"{lab} ({'+' if agg_roi[lab]>=0 else '-'}{abs(agg_roi[lab]):.2f})" for lab in labels],
               autopct='%1.1f%%', startangle=140, explode=explode)
        ax.set_title('ROI by Coin (absolute amounts)')

    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

@portfolio_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_coin():
    if request.method == 'POST':
        coin_name = request.form.get('coin_name', '').strip()
        try:
            quantity = float(request.form.get('quantity', 0))
        except ValueError:
            quantity = 0
        try:
            purchase_price = float(request.form.get('purchase_price', 0))
        except ValueError:
            purchase_price = 0

        if not coin_name or quantity <= 0:
            flash('Please provide a valid coin name and quantity.', 'danger')
        else:
            new_item = Portfolio(user_id=current_user.id, coin_name=coin_name, quantity=quantity, purchase_price=purchase_price)
            db.session.add(new_item)
            db.session.commit()
            flash('Coin added to portfolio.', 'success')
            return redirect(url_for('portfolio.dashboard'))

    return render_template('add_coin.html')


@portfolio_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_coin(id):
    item = Portfolio.query.filter_by(id=id, user_id=current_user.id).first_or_404()

    if request.method == 'POST':
        try:
            item.quantity = float(request.form.get('quantity', item.quantity))
        except ValueError:
            pass
        try:
            item.purchase_price = float(request.form.get('purchase_price', item.purchase_price))
        except ValueError:
            pass

        db.session.commit()
        flash('Portfolio item updated.', 'success')
        return redirect(url_for('portfolio.dashboard'))

    return render_template('edit_coin.html', portfolio=item)


@portfolio_bp.route('/delete/<int:id>', methods=['GET', 'POST'])
@login_required
def delete_coin(id):
    item = Portfolio.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash('Portfolio item deleted.', 'info')
    return redirect(url_for('portfolio.dashboard'))
