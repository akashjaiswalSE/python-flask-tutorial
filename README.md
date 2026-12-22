# Flask To-Do App (DevOps Practice Project)

A simple web application built with Python and Flask, created as a foundational project for practicing **DevOps workflows**, including **Docker** containerization and **Kubernetes** deployment.


## 🛠️ Local Setup & Installation

### 1. Create and Activate a Virtual Environment
Open your terminal in the project's root directory and run:

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### 2. Install Dependencies
You can install Flask directly or install all required packages using `requirements.txt`:

```bash
# Option A: Install via requirements.txt (Recommended)
pip install -r requirements.txt

# Option B: Install Flask directly
pip install Flask
```

### 3. Run the Application
Start the local Flask development server:

```bash
docker run -d -p 27017:27017 --name local-mongo mongo:latest

python app.py

```
Once running, open your browser and visit: **`http://127.0.0.1:5000`**

For Chrome/Edge Brower, visit **`http://192.168.1.12:5000`**


### 4. To Stop the Application
Stop the Application

```bash
docker stop local-mongo

Ctrl + C

```

---

## 📸 UI Preview
![App Screenshot](screenshots/SS_1.jpg.png)

![App Screenshot](screenshots/SS_2.jpg.png)

---

## 🚀 Pushing to a New GitHub Repository

To initialize Git and push this project to a new repository on GitHub, run the following commands in the project root directory:

```bash
git init
git add .
git commit -m "Initial commit: Flask To-Do app"
git branch -M main
git remote add origin https://github.com/<username>/<reponame>.git
git push -u origin main
```

## To Deactivate Virtual Environment

```bash
deactivate
```