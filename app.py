from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary task list
tasks = []

# Home Page
@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)

# Add Task
@app.route("/add", methods=["POST"])
def add_task():

    task = request.form["task"]

    tasks.append(task)

    return redirect("/")

# Delete Task
@app.route("/delete/<int:id>")
def delete_task(id):

    if id < len(tasks):
        tasks.pop(id)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)