# Quick Deployment Guide

## 🚀 Fastest Deployment Options

### Option 1: Railway (Recommended - 2 minutes)

1. Go to [railway.app](https://railway.app) and sign up
2. Click "New Project" → "Deploy from GitHub repo"
3. Connect your repository
4. Add environment variable:
   - Name: `SECRET_KEY`
   - Value: (Use the generated key below)
5. Railway auto-deploys! 🎉

**Generated SECRET_KEY:** (Run `python -c "import secrets; print(secrets.token_hex(32))"` to generate)

---

### Option 2: Render (3 minutes)

1. Go to [render.com](https://render.com) and sign up
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Add environment variables:
   - `SECRET_KEY`: (Generate one)
   - `FLASK_ENV`: `production`
6. Click "Create Web Service"

---

### Option 3: Heroku (5 minutes)

```bash
# 1. Install Heroku CLI
# Download from: https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. Create app
heroku create your-app-name

# 4. Set secret key
heroku config:set SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")

# 5. Deploy
git push heroku main

# 6. Seed database
heroku run python seed_db.py
```

---

## Generate Secret Key

Run this command to generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and use it as your `SECRET_KEY` environment variable.

---

## Required Files (Already Created ✅)

- ✅ `Procfile` - For Heroku/Railway
- ✅ `requirements.txt` - Python dependencies (includes gunicorn)
- ✅ `.gitignore` - Git ignore rules
- ✅ `runtime.txt` - Python version
- ✅ `render.yaml` - Render configuration (optional)
- ✅ `app.py` - Updated for production

---

## Environment Variables to Set

| Variable | Value | Required |
|----------|-------|----------|
| `SECRET_KEY` | Generated key (see above) | ✅ Yes |
| `FLASK_ENV` | `production` | ✅ Yes |
| `PORT` | Auto-set by platform | ❌ No |

---

## Post-Deployment

1. **Seed Database** (run once):
   ```bash
   # Railway
   railway run python seed_db.py
   
   # Render
   render run python seed_db.py
   
   # Heroku
   heroku run python seed_db.py
   ```

2. **Test Your App**:
   - Visit your deployment URL
   - Login with: `demo@example.com` / `DemoPass123`
   - Create a test memory

---

## Troubleshooting

**App won't start?**
- Check that `gunicorn` is in requirements.txt ✅
- Verify Procfile exists ✅
- Check platform logs

**Database errors?**
- Run seed_db.py (see above)
- Check file permissions

**Need help?**
- See `DEPLOYMENT.md` for detailed guides
- Check platform documentation

---

**Ready to deploy! Choose your platform above.** 🚀


