## Deployment & Production Guide

### Development vs Production

#### Development (Current Setup)
```python
# In config.py - Already configured
DEBUG = True
SESSION_COOKIE_SECURE = False
```

#### Production Setup

1. **Change SECRET_KEY**
```bash
# Generate a secure key
python -c "import os; print(os.urandom(24).hex())"

# Add to .env file
SECRET_KEY=your_generated_key_here
```

2. **Update Configuration**
```python
# config.py
class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True  # Enable when using HTTPS
```

3. **Use Production Database**
```bash
# Install PostgreSQL adapter
pip install psycopg2-binary

# Update database URI in .env
SQLALCHEMY_DATABASE_URI=postgresql://user:password@localhost/crypto_db
```

### Deployment Options

#### Option 1: Heroku
```bash
# Create Procfile
web: gunicorn app:app

# Create runtime.txt
python-3.9.13

# Deploy
heroku create your-app-name
git push heroku main
```

#### Option 2: AWS
- Use EC2 instance with Ubuntu
- Install Python, pip, virtualenv
- Clone repository
- Configure with environment variables
- Use Gunicorn + Nginx

#### Option 3: PythonAnywhere
1. Sign up at pythonanywhere.com
2. Upload files via web interface
3. Configure WSGI file
4. Set environment variables
5. Reload web app

#### Option 4: DigitalOcean
1. Create Droplet (Ubuntu)
2. SSH into server
3. Install dependencies
4. Clone repository
5. Use Gunicorn + Supervisor
6. Configure Nginx as reverse proxy

### Production Requirements

#### Install Gunicorn
```bash
pip install gunicorn
```

#### Create WSGI Entry Point
Create `wsgi.py`:
```python
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
```

#### Run with Gunicorn
```bash
gunicorn --workers 4 --bind 0.0.0.0:8000 wsgi:app
```

### Security Checklist

- [x] Password hashing implemented
- [x] Session security configured
- [ ] SSL/HTTPS enabled (production only)
- [ ] CSRF protection (add to forms if needed)
- [ ] SQL injection prevention (SQLAlchemy handles)
- [ ] XSS protection (Jinja2 escapes by default)
- [ ] Input validation implemented
- [ ] Authentication required for protected routes
- [ ] Ownership checks on user data
- [ ] Error messages don't reveal sensitive info

### Environment Variables

`.env` file should contain:
```
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
DATABASE_URL=your-database-url
```

Never commit `.env` to version control!

### Database Migrations

For larger deployments, use Alembic:
```bash
pip install Flask-Migrate
```

Initialize:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### Monitoring & Logging

Add logging to production:
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    handler = RotatingFileHandler('app.log', maxBytes=10240, backupCount=10)
    handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s: %(message)s'))
    app.logger.addHandler(handler)
```

### Performance Optimization

1. **Enable Caching**
```bash
pip install Flask-Caching
```

2. **Database Indexing**
```python
# In models/user.py
username = db.Column(db.String(50), unique=True, index=True, nullable=False)
```

3. **Minify Static Assets**
```bash
pip install flask-assets
```

4. **Use CDN for Static Files**
- Configure S3 bucket for static assets
- CloudFront for distribution

### Backup & Recovery

1. **Database Backups**
```bash
# SQLite
cp instance/database.db instance/database.db.backup

# PostgreSQL
pg_dump dbname > backup.sql
```

2. **Automated Backups**
- Use cron jobs (Linux/Mac)
- Task Scheduler (Windows)
- AWS S3 for remote storage

### Monitoring Tools

Recommended for production:
- **Error Tracking**: Sentry
- **Performance**: New Relic
- **Logging**: ELK Stack
- **Uptime**: Pingdom
- **Analytics**: Google Analytics

### Common Issues

#### Port Permission Denied
```bash
# Use port > 1024 or run with sudo
sudo python app.py  # Not recommended
```

#### Database Connection Pool
```python
# Add to config.py
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}
```

#### Static Files Not Loading
```python
# Ensure correct static folder path
app = Flask(__name__, static_folder='static', static_url_path='/static')
```

### Rate Limiting

Add rate limiting for protection:
```bash
pip install Flask-Limiter
```

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(app, key_func=get_remote_address)

@app.route('/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    # ...
```

### Testing

Add unit tests:
```bash
pip install pytest pytest-flask
```

Example test:
```python
def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
```

### Scaling Considerations

As the application grows:
1. Use message queue (Celery + Redis) for async tasks
2. Implement caching layer (Redis)
3. Use load balancer (Nginx, HAProxy)
4. Scale database (read replicas, sharding)
5. Use microservices for independent scaling

### Final Checklist

- [ ] Change SECRET_KEY
- [ ] Set FLASK_ENV=production
- [ ] Enable HTTPS/SSL
- [ ] Configure proper database
- [ ] Set up error logging
- [ ] Test error handling
- [ ] Backup strategy in place
- [ ] Monitoring configured
- [ ] Performance tested
- [ ] Security audit completed
- [ ] Documentation updated
- [ ] Deploy to staging first

Ready for production!
