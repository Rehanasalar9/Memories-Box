# Steps to Run the Memory Journal Project

## ✅ Step 1: Install Dependencies (Already Completed)

```bash
python -m pip install -r requirements.txt
```

**Output:**
```
Successfully installed Flask-2.3.3 Jinja2-3.1.6 MarkupSafe-3.0.3 Werkzeug-2.3.7 
blinker-1.9.0 click-8.3.0 colorama-0.4.6 itsdangerous-2.2.0
```

---

## ✅ Step 2: Seed the Database (Completed)

```bash
python seed_db.py
```

**Output:**
```
Starting Memory Journal database seeding...
Database seeding completed successfully!
Created 2 users (demo@example.com, friend@example.com)
Created 6 sample memories with images
Images saved to: static\images

Demo credentials:
Email: demo@example.com
Password: DemoPass123
```

**What this does:**
- Creates `database.db` SQLite database
- Adds 2 demo users with hashed passwords
- Creates 6 sample memories with gradient SVG images
- Images are saved in `static/images/` directory

---

## ✅ Step 3: Start the Flask Application (Currently Running)

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://[your-ip]:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: [some-pin-number]
```

**Server Status:** ✅ Running on port 5000

---

## 📍 Step 4: Access the Application

Open your web browser and navigate to:

**http://localhost:5000**

or

**http://127.0.0.1:5000**

---

## 🔑 Login Credentials

**Demo Account:**
- **Email:** `demo@example.com`
- **Password:** `DemoPass123`

---

## 🎯 Available Routes

Once the application is running, you can access:

| Route | Description |
|-------|-------------|
| `/` | Homepage - Shows welcome page or recent memories if logged in |
| `/register` | User registration page |
| `/login` | User login page |
| `/logout` | Logout current user |
| `/memories` | View all your memories (requires login) |
| `/memories/new` | Create a new memory (requires login) |
| `/memories/<id>/edit` | Edit an existing memory (requires login) |
| `/memories/<id>/delete` | Delete a memory (POST request, requires login) |
| `/slideshow` | View memories in slideshow mode (requires login) |

---

## 🛑 To Stop the Server

Press `CTRL+C` in the terminal where the Flask app is running.

---

## 📝 Summary

1. ✅ Dependencies installed
2. ✅ Database seeded with demo data
3. ✅ Flask server running on port 5000
4. 🌐 **Ready to use!** Open http://localhost:5000 in your browser

---

## 🐛 Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can modify `app.py` line 349:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port number
```

### Database Issues
If you need to reset the database, simply run:
```bash
python seed_db.py
```
This will recreate the database with fresh demo data.

### Images Not Showing
Make sure the `static/images/` directory exists and contains the generated images.

