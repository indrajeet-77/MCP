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
        return json.dumps(
            {"message": "No notes are present, please create a note first", "note": []}
        )

    return json.dumps({"count": len(notes), "notes": list(notes.values())})


def get_note(note_id: int) -> str:
    """
    Get a specific note by id

    Args:
        note_id : The ID of the note to be retrived
    """
    if note_id in notes:
        return json.dumps({notes[note_id]})

    return json.dumps({"error": f"Note {note_id} not found"})


def delete_note(note_id: int) -> str:
    """Deletes a note
    Args:
         note_id: The id of the note to delete"""
    deleted = notes.pop(note_id)
    if note_id in notes:
        return json.dumps(
            {"sucess": True, "message": f"Deleted the note {deleted['title']}"}
        )

    return json.dumps({"error": f"note {note_id} not foud"})


def search_notes(keyword: str) -> str:
    """
    Search notes by keyword
    Args:
    keyword: keyword to search for
    """
    results = []
    for note in notes.value():
        if (
            keyword.lower() == note["title"].lower()
            or keyword.lower() == note["content"].lower()
        ):
            results.append(note)
    return json.dumps({"count": len(results), "results": results})


#  Tools registry , maps tool names to functions

TOOLS = {
    "create_note": create_note,
    "list_notes": list_notes,
    "get_note": get_note,
    "delete_note": delete_note,
    "search_notes": search_notes,
}


def execute_tool(tool_name, param: dict) -> str:
    """Executes a tool by name given with parameters"""
    if tool_name not in TOOLS:
        return json.dupms({"Error": f"Unknown tool: {tool_name}"})
    try:
        func = TOOLS[tool_name]
        result = func(**param)
        return result
    except Exception as e:
        return json.dumps({"Error": str(e)})


if __name__ == "__main__":
    print("------------MCP NOTES BACKEND SERVER------------\n")
    print(list_notes())
    print(create_note("Test Note", "This is the content for test note"))
    print(list_notes())
