from flask import Flask, jsonify, request

app = Flask(__name__)

users = {}

@app.route('/')
def home():
    return "✅ Flask REST API is running. Use /users to interact."

# GET all users
@app.route('/users', methods=['GET'])
def get_all_users():
    return jsonify(users)

# GET a specific user
@app.route('/users/<username>', methods=['GET'])
def get_user_by_name(username):
    if username in users:
        return jsonify(users[username])
    return jsonify({'error': 'User not found'}), 404

# POST a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    username = data.get('username')
    if username in users:
        return jsonify({'error': 'User already exists'}), 400
    users[username] = data
    return jsonify({'message': 'User created successfully'}), 201

# PUT update user
@app.route('/users/<username>', methods=['PUT'])
def update_user(username):
    if username not in users:
        return jsonify({'error': 'User not found'}), 404
    data = request.get_json()
    users[username] = data
    return jsonify({'message': 'User updated successfully'})

# DELETE user
@app.route('/users/<username>', methods=['DELETE'])
def delete_user(username):
    if username not in users:
        return jsonify({'error': 'User not found'}), 404
    del users[username]
    return jsonify({'message': 'User deleted successfully'})

if __name__ == '__main__':
    app.run(debug=True)
