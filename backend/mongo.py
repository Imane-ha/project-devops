from flask import Flask, jsonify, request
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from flask_cors import CORS
import os
import sys

# Ensure logs are visible in docker
import logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)

# Config
app.config['MONGO_DBNAME'] = 'mongotask'
# Default to 'mongodb' service name used in docker-compose
app.config['MONGO_URI'] = os.environ.get('MONGO_URI', 'mongodb://mongodb:27017/mongotask')

mongo = PyMongo(app)
CORS(app)

@app.route('/api/tasks', methods=['GET'])
def get_all_tasks():
    try:
        tasks = mongo.db.tasks
        result = []
        for field in tasks.find():
            result.append({'_id': str(field['_id']), 'title': field['title']})
        return jsonify(result)
    except Exception as e:
        app.logger.error(f"Error in get_all_tasks: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/task', methods=['POST'])
def add_task():
    try:
        tasks = mongo.db.tasks 
        data = request.get_json(force=True)
        if not data or 'title' not in data:
            return jsonify({"error": "Missing title"}), 400
            
        title = data['title']
        app.logger.debug(f"Adding task with title: {title}")
        
        # Use insert_one for modern PyMongo
        result = tasks.insert_one({'title': title})
        new_task = tasks.find_one({'_id': result.inserted_id})
        
        if not new_task:
            return jsonify({"error": "Failed to retrieve the new task"}), 500
            
        task_res = {'title' : new_task['title'], '_id': str(new_task['_id'])}
        return jsonify({'result': task_res})
    except Exception as e:
        app.logger.error(f"Error in add_task: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/task/<id>', methods=['PUT'])
def update_task(id):
    try:
        tasks = mongo.db.tasks 
        data = request.get_json(force=True)
        title = data.get('title')
        
        tasks.find_one_and_update({'_id':ObjectId(id)}, {"$set": {"title": title}}, upsert=False)
        new_task = tasks.find_one({'_id': ObjectId(id)})
        
        result = {'title' : new_task['title'], '_id': str(new_task['_id'])}
        return jsonify({"result": result})
    except Exception as e:
        app.logger.error(f"Error in update_task: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/task/<id>', methods=['DELETE'])
def delete_task(id):
    try:
        tasks = mongo.db.tasks 
        response = tasks.delete_one({'_id': ObjectId(id)})
        if response.deleted_count == 1:
            result = {'message' : 'record deleted'}
        else: 
            result = {'message' : 'no record found'}
        return jsonify({'result' : result})
    except Exception as e:
        app.logger.error(f"Error in delete_task: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Listen on all interfaces so container is accessible
    app.run(host='0.0.0.0', port=5000, debug=True)
