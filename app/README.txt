---> Workflow Engine – Simple Explanation

This project is a small workflow engine built as part of the AI Engineering Internship assignment. The main goal was to show that I can design backend logic using Python and FastAPI without using any machine learning.

The idea is to create a system where different steps (called nodes) run one after another, and each step updates a shared state. This shared state is just a dictionary that gets passed through the whole workflow.

🌟 What the System Does

It lets me define a set of steps that should run in order.

Each step can read and update some data.

I added support for simple branching, meaning the workflow can choose a different next step based on conditions.

I also added looping, so a step can repeat until a certain condition is met.

Everything is exposed through FastAPI so the workflow can be created and executed using API calls.


🔧 Tools (Simple Functions)

For the sample workflow, I created a few basic tools such as:

-Extracting functions from a piece of code

-Checking complexity

-Detecting simple issues

-Suggesting improvements

These functions do not use ML. They are just rule-based and very simple, which matches the assignment requirement.



🚀 Sample Workflow I Implemented

The project includes one example workflow called Code Review Agent. It works like this:

-Read the code and count how many functions it has.

-Check how complex the code is by looking for keywords like if, for, etc.

-Look for small issues like long lines or trailing spaces.

-Suggest improvements and increase a “quality score”.

-Repeat the last step until the quality score reaches a target value.

This example shows how state moves forward through different steps and how loops work inside the engine.


🧪 How to Run the Workflow

1️⃣ Install Python

Make sure Python 3.9 or above is installed.

You can check this by running:

python --version

2️⃣ Open the Project Folder

Download or clone this repository, then open the folder in VS Code or any editor.

3️⃣ Create a Virtual Environment (Recommended)

Creating a virtual environment keeps the project dependencies clean.

Commands:

Windows:

python -m venv venv
venv\Scripts\activate


Mac/Linux:

python3 -m venv venv
source venv/bin/activate

4️⃣ Install the Required Python Packages

Install FastAPI and Uvicorn (the web server):

pip install fastapi uvicorn


This project does not require any heavy libraries or machine learning packages.

5️⃣ Start the FastAPI Server

Run the following command from the project folder:

uvicorn app.main:app --reload


If everything is correct, you will see a message saying the server is running.

6️⃣ Open the API Documentation

FastAPI automatically provides a documentation page.

Open this in your browser:

👉 http://127.0.0.1:8000/docs

This page allows you to run the workflow engine without writing any extra code.

7️⃣ Running the Sample Workflow (Code Review Agent)

Inside the /docs page:

Step A — Select

POST /graph/run

Step B — Enter this value in the graph_id box:
code_review

Step C — In the request body, enter an initial state like:
{
  "code": "def hello():\n    print('hi')"
}

Step D — Click Execute

You will receive:

the run_id

the final output state

a simple log showing which steps ran

8️⃣ View the Results Again (Optional)

Copy the run ID and go to:

GET /graph/state/{run_id}

Paste your run ID and click Execute to view stored results.

✔ That’s all!

The project is fully runnable with just:

Python

FastAPI

Uvicorn

A web browser

No database, no ML, no extra setup — everything works out of the box.

📂 Project Focus

The goal of my solution was:

-Keeping everything simple and readable

-Showing understanding of backend logic

-Avoiding complex or unnecessary features

Demonstrating how workflows can be built and executed through APIs



🌱 Improvements I Would Add with More Time

Saving workflows and runs in a database instead of memory

Adding a WebSocket connection for real-time logs

Creating a small UI to visualize the workflow steps

Supporting more complex branching rules