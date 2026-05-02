from flask import Blueprint, jsonify, request
from app.models import properties, bookings

api = Blueprint("api", __name__)

@api.route("/properties", methods=["GET"])
def list_properties():
    return jsonify(properties)

@api.route("/properties/<int:property_id>", methods=["GET"])
def property_details(property_id):
    for prop in properties:
        if prop["id"] == property_id:
            return jsonify(prop)
    return jsonify({"error": "Property not found"}), 404

@api.route("/book", methods=["POST"])
def create_booking():
    data = request.json
    bookings.append(data)
    return jsonify({"message": "Booking successful", "booking": data})
