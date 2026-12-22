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
python app.py
```
Once running, open your browser and visit: **`http://127.0.0.1:5000`**

---

## 📸 UI Preview
![App Screenshot](screenshots/home-page.png)
*(Update the file path above to match your screenshot's filename)*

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



## App Preview
![To-Do App Screenshot]
(screenshots/SS_1.png)

(screenshots/SS_2.png)
