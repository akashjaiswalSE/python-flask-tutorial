This is a simple Python Project - created using Flask

For learning purpose in DevOps - Docker and Kubernetes


commands used:
python -m venv venv  # creating virtual env
venv\Scripts\activate # Activate virtual env on Windows
source venv/bin/activate # Activate virtual env on Mac/Linux


pip install Flask # install Flask directly via terminal
or
pip install -r requirements.txt # to install all dependencies via requirements.txt file


python app.py # to run project

http://127.0.0.1:5000 # project will run on this port



// Create new repo in git and used below commands for pushing project on git
// Execute these commands in terminal, in project path
git init
git add .
git commit -m "Initial commit: Flask To-Do app"
git branch -M main
git remote add origin https://github.com
git push -u origin main
