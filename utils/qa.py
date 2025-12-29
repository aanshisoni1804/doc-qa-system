from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import re

# -------------------------------------
# Table-based answer extractor (NEW)
def get_answer_from_tables(query, tables):
    query_lower = query.lower()
    
    # Identify what info we need
    if "moon" in query_lower:
        column = "moons"
    elif "diameter" in query_lower:
        column = "diameter"
    elif "atmosphere" in query_lower:
        column = "atmosphere"
    else:
        return None  # not a table-based query

    # Try to find planet in query
    planet_match = re.search(r'\b(mercury|venus|earth|mars|jupiter|saturn|uranus|neptune)\b', query_lower)
    if not planet_match:
        return None  # can't identify planet

    planet = planet_match.group(1).capitalize()

    for row in tables:
        if len(row) < 4:
            continue
        row_name = row[0].strip().lower()
        if row_name == planet.lower():
            try:
                if column == "moons":
                    return f"{planet} has {row[1]} moons."
                elif column == "diameter":
                    return f"The diameter of {planet} is {row[2]}."
                elif column == "atmosphere":
                    return f"The atmosphere of {planet} is {row[3]}."
            except:
                pass  # index issues fallback
    return None  # fallback

# -------------------------------------
# Default fallback answer cleaner (optional)
def clean_table_answer(answer_text, query):
    keyword = query.strip().lower()
    lines = answer_text.split("\n")

    best_line = ""
    for line in lines:
        line_lower = line.lower()
        if keyword in line_lower:
            if "|" in line or len(line.split()) >= 4:
                best_line = line.strip()
                break

    if best_line:
        return best_line
    for line in lines:
        if keyword in line.lower():
            return line.strip()
    return answer_text


# -------------------------------------
# Final QA logic
def get_best_answer(query_embedding, chunk_embeddings, chunks, query="", threshold=0.3, tables=None):
    # ✅ Try to answer from tables directly first
    if tables:
        direct_answer = get_answer_from_tables(query, tables)
        if direct_answer:
            return {
                "answer": direct_answer,
                "confidence": 1.0  # max confidence if table matched
            }

    # Fallback to semantic chunk search
    similarities = cosine_similarity([query_embedding], chunk_embeddings)[0]
    top_idx = int(np.argmax(similarities))
    top_score = float(similarities[top_idx])
    top_answer = chunks[top_idx]

    if top_score >= threshold:
        clean_answer = clean_table_answer(top_answer, query)
        return {
            "answer": clean_answer.strip(),
            "confidence": top_score
        }
    else:
        return {
            "answer": "Sorry, I couldn't find a confident answer in the document.",
            "confidence": top_score
        }
