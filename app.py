from flask_cors import CORS

import pdfplumber
from flask import Flask, request, jsonify
import os
from utils.summarizer import generate_summary
from utils.embedding import embed_chunks, embed_query
from logger import logger  # ✅ Logging added
from utils.session_utils import save_session, load_session
from utils.qa import get_best_answer, clean_table_answer, get_answer_from_tables

# ----------------------------------------
def split_text_to_chunks(text, max_chunk_size=300):
    sentences = text.split('. ')
    chunks = []
    chunk = ''
    for sentence in sentences:
        if len(chunk) + len(sentence) < max_chunk_size:
            chunk += sentence + '. '
        else:
            chunks.append(chunk.strip())
            chunk = sentence + '. '
    if chunk:
        chunks.append(chunk.strip())
    return chunks

# ----------------------------------------
stored_chunks = []
stored_chunk_embeddings = []
stored_text = ""
stored_summary = ""
stored_tables = []

# ----------------------------------------
app = Flask(__name__)
CORS(app)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ----------------------------------------
session_data = load_session()
if session_data:
    stored_text = session_data["text"]
    stored_summary = session_data["summary"]
    stored_chunks = session_data["chunks"]
    stored_chunk_embeddings = session_data["chunk_embeddings"]
    stored_tables = session_data.get("tables", [])
    logger.info(f"[SESSION LOADED] Chunks: {len(stored_chunks)}")

# ----------------------------------------
@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files['file']
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        full_text = ""
        global stored_chunks, stored_chunk_embeddings, stored_text, stored_summary, stored_tables
        stored_tables = []

        with pdfplumber.open(filepath) as pdf:
            for page_num, page in enumerate(pdf.pages):
                page_text = page.extract_text() or ""
                logger.debug(f"[PAGE {page_num+1}] TEXT: {page_text[:100]} ...")
                full_text += page_text + "\n"

                tables = page.extract_tables()
                for table in tables:
                    for row in table:
                        cleaned_row = [cell.strip() if cell else "" for cell in row]
                        stored_tables.append(cleaned_row)
                        logger.debug(f"[TABLE ROW] {cleaned_row}")
                        full_text += " | ".join(cleaned_row) + "\n"
                full_text += "\n"

        if not full_text.strip():
            return jsonify({"error": "PDF has no readable content."}), 400

        logger.info(f"[TEXT EXTRACTED] Length: {len(full_text)}")

        summary = generate_summary(full_text)
        logger.info("[SUMMARY GENERATED]")

        chunks = split_text_to_chunks(full_text)
        stored_chunks = chunks
        stored_chunk_embeddings = embed_chunks(chunks)
        stored_text = full_text
        stored_summary = summary

        save_session(stored_text, stored_summary, stored_chunks, stored_chunk_embeddings, stored_tables)
        logger.info("[SESSION SAVED]")

        return jsonify({
            "filename": file.filename,
            "summary": summary
        })

    except Exception as e:
        logger.exception("[UPLOAD ERROR]")
        return jsonify({"error": str(e)}), 500

    finally:
        logger.info("[UPLOAD] Request handled.")

# ----------------------------------------
@app.route('/ask', methods=['POST'])
def ask_question():
    try:
        data = request.get_json()
        query = data.get("query", "")
        logger.info(f"[QUERY RECEIVED]: {query}")

        if not query or not stored_chunks:
            return jsonify({"error": "No document uploaded or invalid question."}), 400

        if stored_tables:
            table_ans = get_answer_from_tables(query, stored_tables)
            if table_ans:
                logger.info(f"[ANSWER FROM TABLE]: {table_ans}")
                return jsonify({
                    "answer": table_ans,
                    "source": "table"
                })

        query_embedding = embed_query(query)
        answer_data = get_best_answer(
            query_embedding,
            stored_chunk_embeddings,
            stored_chunks,
            query=query
        )

        logger.info(f"[ANSWER FROM TEXT]: {answer_data}")
        return jsonify(answer_data)

    except Exception as e:
        logger.exception("[ASK ERROR]")
        return jsonify({"error": str(e)}), 500

    finally:
        logger.info("[ASK] Request handled.")

# ----------------------------------------
@app.route('/get-summary', methods=['GET'])
def get_summary():
    if not stored_summary:
        return jsonify({"error": "No summary available."}), 400
    return jsonify({"summary": stored_summary})

# ----------------------------------------
if __name__ == '__main__':
    app.run(debug=True)
