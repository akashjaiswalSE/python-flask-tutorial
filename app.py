import os
from flask import Flask, render_template, request, redirect, url_for, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Connect to MongoDB (defaults to local if MONGO_URI is not set)
mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(mongo_uri)
db = client["todo_db"]
tasks_collection = db["tasks"]


# --- WEB UI ROUTES ---
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        new_task = request.form.get("task")
        if new_task:
            tasks_collection.insert_one({"title": new_task, "done": False})
        return redirect(url_for("index"))

    # Fetch all tasks from MongoDB
    tasks = list(tasks_collection.find())
    return render_template("index.html", tasks=tasks)


@app.route("/delete/<task_id>")
def delete(task_id):
    tasks_collection.delete_one({"_id": ObjectId(task_id)})
    return redirect(url_for("index"))


# --- REST API ENDPOINTS (JSON) ---
@app.route("/api/tasks", methods=["GET"])
def get_tasks_api():
    tasks = []
    for task in tasks_collection.find():
        tasks.append({
            "id": str(task["_id"]),
            "title": task["title"],
            "done": task.get("done", False)
        })
    return jsonify(tasks), 200


@app.route("/api/tasks", methods=["POST"])
def create_task_api():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Task title is required"}), 400

    result = tasks_collection.insert_one({
        "title": data["title"],
        "done": False
    })
    return jsonify({
        "id": str(result.inserted_id),
        "title": data["title"],
        "done": False
    }), 201


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task_api(task_id):
    result = tasks_collection.delete_one({"_id": ObjectId(task_id)})
    if result.deleted_count == 0:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task deleted"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
