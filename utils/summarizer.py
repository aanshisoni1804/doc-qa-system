from transformers import pipeline

# Load BART model once
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# -----------------------------
# Split long text into chunks
def split_text(text, chunk_size=900):
    chunks = []
    while len(text) > chunk_size:
        split_at = text.rfind('.', 0, chunk_size) + 1
        if split_at == 0:
            split_at = chunk_size
        chunks.append(text[:split_at].strip())
        text = text[split_at:].strip()
    if text:
        chunks.append(text.strip())
    return chunks

# -----------------------------
# Generate clean final summary
def generate_summary(text):
    chunks = split_text(text)
    summaries = []

    for i, chunk in enumerate(chunks):
        try:
            output = summarizer(chunk, max_length=200, min_length=50, do_sample=False)
            summary = output[0]['summary_text'].strip()
            summaries.append(summary)
        except Exception as e:
            print(f"[SUMMARY ERROR] Chunk {i}: {str(e)}")
            continue

    # Remove duplicates and join
    seen = set()
    unique_summaries = []
    for line in summaries:
        if line not in seen:
            unique_summaries.append(line)
            seen.add(line)

    final_summary = "\n".join(unique_summaries)
    return final_summary
