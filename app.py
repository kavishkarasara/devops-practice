from flask import Flask, jsonify

app = Flask(__name__)


tasks = [
    {"id": 1, "task": "Learn Linux basics", "done": True},
    {"id": 2, "task": "Learn Git & GitHub", "done": True},
    {"id": 3, "task": "Learn Docker", "done": False}
]

@app.route('/')
def home():
    return "<h1>My DevOps Practice App</h1><p>Go to /tasks to see my todo list!</p>"

@app.route('/tasks')
def get_tasks():
    return jsonify(tasks)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
