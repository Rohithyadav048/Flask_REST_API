#  Flask REST API

A simple and beginner-friendly REST API with Flask for managing user data using CRUD operations (Create, Read, Update, Delete). This API uses an in-memory Python dictionary to simulate a database.

# Project Objective
To build a Flask-based RESTful API that allows:
- Creating user records
- Reading all users or a specific user
- Updating user data
- Deleting users

This project aims to help beginners understand how RESTful APIs work and how endpoints are handled using Flask.


# Technologies Used
1. Python 3 - Programming Language 
2. Flask -  Web Framework 
3. Postman - API Testing Tool 



# How It Works

The server is started using `python app.py`
- Endpoints are available at: `http://127.0.0.1:5000/`
- Each user is stored as a dictionary inside the `users` dictionary
- The API supports:
1. `GET /users` – Get all users
2. `GET /users/<username>` – Get details of a specific user
3. `POST /users` – Create a new user
4. `PUT /users/<username>` – Update existing user
5. `DELETE /users/<username>` – Delete a user




# Project Structure

1. app.py -  Main Flask application with API routes
2. README.md - Project documentation





# Sample Terminal Output
PS D:\Rohith files\Internship tasks\Task 4\Flask_REST_API> python app.py
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with watchdog (windowsapi)
 * Debugger is active!
 * Debugger PIN: 472-261-486

Output:
✅ Flask REST API is running. Use /users to interact.



# API Testing
All routes were successfully tested using Postman, including:
1. Creating a user with POST
2. Fetching all users with GET
3. Viewing a single user with GET /<username>
4. Updating a user with PUT
5. Deleting a user with DELETE

# # 📸 Sample Output in Postman
![POST method Output](Output1_POST.png)
![GET method Output](Output2_GET.png)
![PUT method Output](Output3_PUT.png)
![DELETE method Output](Output4_DELETE.png)