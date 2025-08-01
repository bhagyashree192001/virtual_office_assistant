from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'virtual_secret_key'

tasks = []
meetings = []

@app.route('/')
def index():
    return render_template('dashboard.html', tasks=tasks, meetings=meetings)

@app.route('/add_task', methods=['POST'])
def add_task():
    task = request.form['task']
    if task:
        tasks.append({'task': task, 'time': datetime.now().strftime('%Y-%m-%d %H:%M')})
        flash('Task added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/schedule_meeting', methods=['POST'])
def schedule_meeting():
    title = request.form['title']
    time = request.form['time']
    if title and time:
        meetings.append({'title': title, 'time': time})
        flash('Meeting scheduled!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)