from flask import Flask, render_template, request, redirect, url_for
from todo import TodoManager, Task  # מייבאים את מה שכתבת קודם

app = Flask(__name__)
manager = TodoManager()
manager.load_from_file()

@app.route('/')
def index():
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    sorted_tasks = sorted(manager.tasks, key=lambda x: (x.completed, priority_order.get(x.priority, 2)))
    return render_template('index.html', tasks=sorted_tasks)

@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    priority = request.form.get('priority')
    if title:
        manager.add_task(title, priority)
        manager.save_to_file()
    return redirect(url_for('index'))

@app.route('/complete/<task_id>')
def complete(task_id):
    for task in manager.tasks:
        if task.id == task_id:
            task.completed = True
            break
    manager.save_to_file()
    return redirect(url_for('index'))

@app.route('/delete/<task_id>')
def delete(task_id):
    manager.tasks = [t for t in manager.tasks if t.id != task_id]
    manager.save_to_file()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)