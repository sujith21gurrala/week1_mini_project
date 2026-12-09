from flask import Blueprint, request, jsonify
from app.models import db, Category, Note

main = Blueprint("main", __name__)


# Create Category
@main.route("/categories", methods=["POST"])
def create_category():
    data = request.get_json()

    category = Category(name=data["name"])
    db.session.add(category)
    db.session.commit()

    return jsonify({
        "message": "Category created",
        "id": category.id,
        "name": category.name
    }), 201


# Get Categories
@main.route("/categories", methods=["GET"])
def get_categories():
    categories = Category.query.all()

    return jsonify([
        {"id": c.id, "name": c.name}
        for c in categories
    ])


# Create Note
@main.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()

    note = Note(
        title=data["title"],
        content=data["content"],
        category_id=data["category_id"]
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({
        "message": "Note created",
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "category_id": note.category_id
    }), 201


# Get All Notes
@main.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.all()

    return jsonify([
        {
            "id": n.id,
            "title": n.title,
            "content": n.content,
            "category_id": n.category_id
        }
        for n in notes
    ])


# Get Single Note
@main.route("/notes/<int:id>", methods=["GET"])
def get_note(id):
    note = db.session.get(Note, id)

    if not note:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "category_id": note.category_id
    })


# Update Note
@main.route("/notes/<int:id>", methods=["PUT"])
def update_note(id):
    note = db.session.get(Note, id)

    if not note:
        return jsonify({"error": "Note not found"}), 404

    data = request.get_json()

    note.title = data["title"]
    note.content = data["content"]
    note.category_id = data["category_id"]

    db.session.commit()

    return jsonify({"message": "Note updated"})


# Delete Note
@main.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    note = db.session.get(Note, id)

    if not note:
        return jsonify({"error": "Note not found"}), 404

    db.session.delete(note)
    db.session.commit()

    return jsonify({"message": "Note deleted"})