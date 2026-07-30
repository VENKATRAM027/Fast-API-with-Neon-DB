⚡ FastAPI with Neon DB
🚀 Project Overview
This repository contains a backend API project demonstrating the core functionalities of FastAPI, from basic routing to database integration. The application explores different methods of state management, including in-memory dictionaries, local file handling, and persistent data storage using a Serverless PostgreSQL database (Neon DB). It also includes exploratory Jupyter Notebooks for interacting with Generative AI models.  
PY
+ 2

🛠️ Tech Stack
Framework: FastAPI  
PY


Database: PostgreSQL (Neon DB)  
PY

Database Driver: psycopg2

  
PY

Data Validation: Pydantic  
PY


AI Integration: OpenAI API, Gemini Image Preview (via Euron API Gateway)  
IPYNB

📁 Key Features
In-Memory CRUD: Basic endpoints designed to add and retrieve student records using Python dictionaries.  
PY

Local File Storage: Functionality to append incoming student payload data (id, name, age) directly into a local students.txt file.  
PY

PostgreSQL Integration: A dedicated endpoint connecting to a Neon database using a custom connection URL to insert validated student data into a students table.  
PY

Generative AI Notebooks: Embedded Jupyter notebooks demonstrating API calls for generating text (using gpt-4.1-nano) and creating photorealistic images.  
IPYNB

🌐 API Endpoints
General & Routing Testing
GET /: Returns a standard "Hello, World!" health-check message.  


GET /venkat: Returns a personalized string introducing the creator as an AI Engineer.  


In-Memory Student Data Operations
GET /students: Retrieves the full dictionary of existing students.  


GET /students/{stud_id}: Retrieves a specific student's details by their ID.  


GET /add_student: Adds a new student using URL query parameters.  


POST /add_student_diff: Hardcodes a new entry into the student dictionary.  


POST /add_student_new_value: Accepts a JSON payload containing stud_id and name via a Pydantic model to add a student.  


Persistent Storage Operations
POST /students: Accepts student data (id, name, age) and saves it locally to students.txt.  


POST /students/db/insert: Connects to the Neon DB via psycopg2 and executes an INSERT INTO query to save the student payload directly to the database.  


⚙️ Setup and Installation
Clone the repository:

Bash
git clone https://github.com/VENKATRAM027/Fast-API-with-Neon-DB.git
cd Fast-API-with-Neon-DB
Install dependencies:
Ensure you have fastapi, uvicorn, pydantic, and psycopg2 installed.

Bash
pip install fastapi uvicorn pydantic psycopg2-binary
Configure the Database:

Update the db_url variable in the database integration script with your specific Neon DB connection string.  


Ensure a students table exists in your Neon database with id, name, and age columns.  


Run the application:

Bash
uvicorn main:app --reload
