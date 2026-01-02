import json

notes = {}

note_counter = 0


def create_note(title: str, content: str) -> str:
    """
    Create a new note

    Args:
        title : Title of the note
        content : Content of the note

    """
    global note_counter
    note_counter = +1

    notes[note_counter] = {
        "id": note_counter,
        "title": title,
        "content": content,
    }
    return json.dumps(
        {"success": True, "note_id": note_counter, "message": f"Note '{title}' created"}
    )


def list_notes() -> str:
    """List all the created notes"""

    if not notes:
        return json.drops(
            {"message": "No notes are present, please create a note first", "note": []}
        )

    return json.drops({"count": len(notes), "notes": list(notes.values())})


def get_note(note_id: int) -> str:
    """
    Get a specific note by id

    Args:
        note_id : The ID of the note to be retrived
    """
    if note_id in notes:
        return json.dumps({notes[note_id]})

    return json.dumps({"error": f"Note {note_id} not found"})


def delete_node(note_id: int) -> str:
    """Deletes a note
    Args:
         note_id: The id of the note to delete"""
    deleted = notes.pop(note_id)
    if note_id in notes:
        return json.dumps(
            {"sucess": True, "message": f"Deleted the note {deleted['title']}"}
        )

    return json.dumps({"error": f"note {note_id} not foud"})
