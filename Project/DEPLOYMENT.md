# Deployment Guide - Memory Journal

This guide covers deploying the Memory Journal application to various platforms.

## Prerequisites

- Git installed
- Account on your chosen deployment platform
- Python 3.8+ installed locally (for testing)

## Quick Deploy Options

### Option 1: Railway (Recommended - Easiest)

Railway is the easiest platform for deploying Flask apps.

#### Steps:

1. **Install Railway CLI** (optional, can use web interface):
   ```bash
   npm i -g @railway/cli
   railway login
   ```

2. **Initialize Railway Project**:
   ```bash
   railway init
   ```

3. **Set Environment Variables**:
   ```bash
   railway variables set SECRET_KEY=your-secret-key-here
   railway variables set FLASK_ENV=production
   ```

4. **Deploy**:
   ```bash
   railway up
   ```

5. **Or use Web Interface**:
   - Go to [railway.app](https://railway.app)
   - Click "New Project"
   - Connect your GitHub repository
   - Railway will auto-detect Flask and deploy
   - Add environment variables in the dashboard

**Free Tier:** 500 hours/month, $5 credit

---

### Option 2: Render

#### Steps:

1. **Create Account** at [render.com](https://render.com)

2. **New Web Service**:
   - Connect your GitHub repository
   - Choose Python 3 environment
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

3. **Environment Variables**:
   - `SECRET_KEY`: Generate a strong random key
   - `FLASK_ENV`: `production`

4. **Deploy**: Render will automatically deploy

**Free Tier:** Free web service with 750 hours/month

---

### Option 3: Heroku

#### Steps:

1. **Install Heroku CLI**:
   Download from [devcenter.heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login to Heroku**:
   ```bash
   heroku login
   ```

3. **Create Heroku App**:
   ```bash
   heroku create your-app-name
   ```

4. **Set Environment Variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key-here
   heroku config:set FLASK_ENV=production
   ```

5. **Initialize Git** (if not already):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

6. **Deploy**:
   ```bash
   git push heroku main
   ```

7. **Run Database Seeding** (one-time):
   ```bash
   heroku run python seed_db.py
   ```

**Note:** Heroku free tier is no longer available, but paid plans start at $5/month

---

### Option 4: PythonAnywhere

#### Steps:

1. **Create Account** at [pythonanywhere.com](https://www.pythonanywhere.com)

2. **Upload Files**:
   - Use the Files tab to upload your project files
   - Or clone from GitHub

3. **Install Dependencies**:
   - Go to Bash console
   - Run: `pip3.10 install --user -r requirements.txt`

4. **Create Web App**:
   - Go to Web tab
   - Click "Add a new web app"
   - Choose Flask and Python 3.10
   - Point to your `app.py`

5. **Set Environment Variables**:
   - In Web tab, add to WSGI configuration file:
     ```python
     import os
     os.environ['SECRET_KEY'] = 'your-secret-key'
     ```

6. **Reload** the web app

**Free Tier:** Free account with limited features

---

### Option 5: DigitalOcean App Platform

#### Steps:

1. **Create Account** at [digitalocean.com](https://www.digitalocean.com)

2. **Create App**:
   - Connect GitHub repository
   - Select Python buildpack
   - Auto-detects Flask

3. **Configure**:
   - Build Command: `pip install -r requirements.txt`
   - Run Command: `gunicorn app:app`
   - Environment Variables:
     - `SECRET_KEY`
     - `FLASK_ENV=production`

4. **Deploy**

**Pricing:** Starts at $5/month

---

## Environment Variables

Set these in your deployment platform:

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Secret key for Flask sessions | Generate with: `python -c "import secrets; print(secrets.token_hex(32))"` |
| `FLASK_ENV` | Flask environment | `production` |
| `PORT` | Server port (usually auto-set) | `5000` |

---

## Generating Secret Key

Run this command to generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and use it as your `SECRET_KEY` environment variable.

---

## Database Considerations

### SQLite (Current Setup)
- ✅ Good for: Small projects, prototypes, low traffic
- ❌ Limited for: High traffic, concurrent writes, scalability

### Production Database Options

For production, consider migrating to:

1. **PostgreSQL** (Recommended):
   - Use `psycopg2` adapter
   - Most platforms offer managed PostgreSQL

2. **MySQL/MariaDB**:
   - Use `pymysql` or `mysql-connector-python`

3. **Cloud Databases**:
   - AWS RDS
   - Google Cloud SQL
   - Azure Database

---

## Post-Deployment Steps

1. **Seed Database** (if using SQLite):
   ```bash
   # On Railway/Render:
   railway run python seed_db.py
   # or
   render run python seed_db.py
   ```

2. **Verify Deployment**:
   - Visit your app URL
   - Test login functionality
   - Create a test memory

3. **Monitor Logs**:
   - Check platform logs for errors
   - Set up error tracking (Sentry, etc.)

---

## Custom Domain Setup

Most platforms allow custom domains:

1. **Railway/Render**: Dashboard → Settings → Custom Domain
2. **Heroku**: Dashboard → Settings → Domains
3. **DigitalOcean**: Settings → Domains

Point your domain's DNS to the platform's provided DNS settings.

---

## SSL/HTTPS

Most platforms provide free SSL certificates automatically:
- Railway: Automatic HTTPS
- Render: Automatic HTTPS
- Heroku: Automatic HTTPS
- DigitalOcean: Automatic HTTPS

---

## Troubleshooting

### App Won't Start
- Check logs: `railway logs` or platform logs
- Verify `gunicorn` is in requirements.txt
- Check Procfile format is correct

### Database Errors
- Ensure database file is writable
- For SQLite: Check file permissions
- Consider migrating to PostgreSQL for production

### Static Files Not Loading
- Verify `static` folder structure
- Check Flask static folder configuration
- Ensure files are committed to git

### Port Errors
- Most platforms auto-set PORT variable
- Ensure app uses: `port = int(os.environ.get('PORT', 5000))`

---

## Security Checklist

- [ ] Secret key is set via environment variable
- [ ] Debug mode is disabled in production
- [ ] HTTPS is enabled
- [ ] Database credentials are secure
- [ ] File uploads are validated
- [ ] SQL injection prevention (parameterized queries - already implemented)
- [ ] XSS protection (Flask auto-escapes templates)

---

## Performance Optimization

1. **Use Production WSGI Server**: Gunicorn (already configured)
2. **Enable Gunicorn Workers**: Update Procfile:
   ```
   web: gunicorn app:app --workers 4 --threads 2
   ```
3. **Add Caching**: Consider Flask-Caching
4. **CDN for Static Files**: Use CloudFlare or similar
5. **Database Indexing**: Add indexes for frequently queried fields

---

## Monitoring

Consider adding:
- **Sentry**: Error tracking
- **Uptime Robot**: Uptime monitoring
- **Logging**: Structured logging with log rotation

---

## Support

For platform-specific issues:
- Railway: [docs.railway.app](https://docs.railway.app)
- Render: [render.com/docs](https://render.com/docs)
- Heroku: [devcenter.heroku.com](https://devcenter.heroku.com)
- DigitalOcean: [docs.digitalocean.com](https://docs.digitalocean.com)

---

## Quick Deploy Command Summary

### Railway
```bash
railway init
railway variables set SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
railway up
```

### Render
1. Connect GitHub repo
2. Set environment variables
3. Deploy automatically

### Heroku
```bash
heroku create your-app-name
heroku config:set SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
git push heroku main
heroku run python seed_db.py
```

---

**Ready to deploy! Choose your platform and follow the steps above.** 🚀


