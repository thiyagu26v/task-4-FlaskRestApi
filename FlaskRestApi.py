from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user store
users = {}

# Get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users.values())), 200

# Add new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    if not data or 'id' not in data or 'name' not in data:
        return jsonify({'error': 'Invalid data'}), 400

    user_id = data['id']
    if user_id in users:
        return jsonify({'error': 'User already exists'}), 409

    users[user_id] = data
    return jsonify({'message': 'User created', 'user': data}), 201

# Update user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    data = request.json
    users[user_id].update(data)
    return jsonify({'message': 'User updated', 'user': users[user_id]}), 200

# Delete user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    del users[user_id]
    return jsonify({'message': 'User deleted'}), 200


if __name__ == '__main__':
    app.run(debug=True)
