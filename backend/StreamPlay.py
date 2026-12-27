from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
from bson.errors import InvalidId

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb://localhost:27017/")
db = client['overlay_db']
overlays = db['overlays']

@app.route('/overlay', methods=['POST'])
def create_overlay():
    data = request.json
    
    result = overlays.insert_one(data)
    return jsonify({"message": "Overlay created", "_id": str(result.inserted_id)}), 201

@app.route('/overlay', methods=['GET'])
def get_overlays():
    
    all_overlays = list(overlays.find({}))
    for overlay in all_overlays:
        overlay['_id'] = str(overlay['_id'])
    return jsonify(all_overlays), 200

@app.route('/overlay/<overlay_id>', methods=['PUT'])
def update_overlay(overlay_id):
    data = request.json or {}
    data.pop('_id', None)
    try:
        overlays.update_one({'_id': ObjectId(overlay_id)}, {'$set': data})
    except InvalidId:
        return jsonify({"error": "Invalid overlay id"}), 400
    return jsonify({"message": "Overlay updated"}), 200

@app.route('/overlay/<overlay_id>', methods=['DELETE'])
def delete_overlay(overlay_id):
    
    try:
        overlays.delete_one({'_id': ObjectId(overlay_id)})
    except InvalidId:
        return jsonify({"error": "Invalid overlay id"}), 400
    return jsonify({"message": "Overlay deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
