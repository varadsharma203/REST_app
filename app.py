from flask import Flask, request, jsonify

# Initialize the Flask application
app = Flask(__name__)

# In-memory data store for users
# This is a simple Python dictionary where the key is the user ID. 
users = {}
next_user_id = 1

# --- 1. GET: Base Route (Health Check) ---
@app.route('/')
def home():
    """A simple route to check if the API is running."""
    return 'User Management API is running! Access /users for the main resource.'

# ----------------------------------------------
# --- 2. POST: Create a New User (CREATE) ---
# ----------------------------------------------
@app.route('/users', methods=['POST'])
def create_user():
    """Creates a new user based on JSON data in the request body."""
    global next_user_id
    
    # request.json parses the incoming JSON payload into a Python dictionary. [cite: 17]
    user_data = request.json
    
    # Basic validation
    if not user_data or 'username' not in user_data or 'email' not in user_data:
        # Returns a 400 status code for Bad Request. 
        return jsonify({"error": "Missing 'username' or 'email' in the request body."}), 400 

    # Assign a unique ID and store the user
    user_id = next_user_id
    new_user = {
        "id": user_id,
        "username": user_data['username'],
        "email": user_data['email']
    }
    users[user_id] = new_user
    next_user_id += 1
    
    # Returns the created user with a 201 status code (Created). 
    return jsonify(new_user), 201 

# ---------------------------------------------
# --- 3. GET: Retrieve Users (READ) ---
# ---------------------------------------------

# Route to get all users
@app.route('/users', methods=['GET'])
def get_all_users():
    """Returns a list of all user records."""
    # Returns a 200 status code (OK). 
    return jsonify(list(users.values())), 200 

# Route to get a specific user by ID
# <int:user_id> tells Flask to expect an integer in this part of the URL.
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Returns a specific user record by ID."""
    user = users.get(user_id)
    
    if user:
        # Returns a 200 status code (OK). 
        return jsonify(user), 200
    else:
        # Returns a 404 status code (Not Found). 
        return jsonify({"error": f"User with ID {user_id} not found."}), 404

# ---------------------------------------------
# --- 4. PUT: Update an Existing User (UPDATE) ---
# ---------------------------------------------
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Updates an existing user record by ID."""
    user = users.get(user_id)
    
    if user is None:
        # Returns a 404 status code (Not Found). 
        return jsonify({"error": f"User with ID {user_id} not found."}), 404
    
    update_data = request.json
    
    if not update_data:
        # Returns a 400 status code (Bad Request). 
        return jsonify({"error": "No update data provided."}), 400

    # Only update fields that are provided in the request
    if 'username' in update_data:
        user['username'] = update_data['username']
    if 'email' in update_data:
        user['email'] = update_data['email']
        
    users[user_id] = user # Store the updated user back (not strictly necessary with dicts, but good practice)
    
    # Returns the updated user with a 200 status code (OK). 
    return jsonify(user), 200

# ---------------------------------------------
# --- 5. DELETE: Remove a User (DELETE) ---
# ---------------------------------------------
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Deletes a specific user record by ID."""
    if user_id in users:
        del users[user_id]
        # Returns a 204 status code (No Content) for a successful deletion.
        return '', 204
    else:
        # Returns a 404 status code (Not Found). 
        return jsonify({"error": f"User with ID {user_id} not found."}), 404

# --- Run the application ---
if __name__ == '__main__':
    # Setting debug=True restarts the server automatically on code changes 
    # and provides helpful error messages. [cite: 19]
    app.run(debug=True)
