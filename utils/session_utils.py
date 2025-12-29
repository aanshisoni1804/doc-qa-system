import json
import os

SESSION_FILE = "session_store.json"

def save_session(text, summary, chunks, chunk_embeddings, tables=None):
    try:
        session_data = {
            "text": text,
            "summary": summary,
            "chunks": chunks,
            "chunk_embeddings": [list(map(float, emb)) for emb in chunk_embeddings]
        }

        if tables is not None:
            session_data["tables"] = tables  # ✅ Add only if available

        with open(SESSION_FILE, "w", encoding="utf-8") as f:
            json.dump(session_data, f, indent=2)

        print("[SESSION SAVED] File:", SESSION_FILE)

    except Exception as e:
        print("[ERROR] Failed to save session:", e)

def load_session():
    if not os.path.exists(SESSION_FILE):
        print("[INFO] No session file found.")
        return None

    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            print("[SESSION LOADED] File:", SESSION_FILE)
            return data
    except Exception as e:
        print("[ERROR] Failed to load session:", e)
        return None
