# Digital Detective — AI-Assisted Evidence Investigation System

A fictional-case investigation demo built with Python and Streamlit. It includes custom data structures and graph algorithms, a SQLite database, an evidence timeline, relationship visualization, and a local evidence-analysis assistant.

## 1. Requirements
- Python 3.10 or newer
- Internet connection only if you later add an external AI API. The supplied demo works offline after installing packages.

## 2. Install and run

Open a terminal in this folder:

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\\Scripts\\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

Start the application:
```bash
streamlit run app.py
```

Streamlit will show a local URL, usually http://localhost:8501.

## 3. What's included
- Case overview and suspect profiles
- Evidence records and witness statements
- Custom Graph class using an adjacency list
- Custom BFS and DFS
- Custom Stack, Queue, Linked List and Binary Search Tree
- Chronological event sorting and binary search
- Relationship graph visualization
- Evidence summarization and contradiction flags
- Evidence-grounded question answering (local demo assistant)
- Downloadable investigation report

## 4. Important AI note
This starter version includes a local, deterministic analysis engine so the project runs without API keys, internet access, or paid services. It extracts simple claims and flags possible inconsistencies using transparent rules. In your viva, describe this accurately as a rule-based/NLP-style evidence assistant, not as a trained large language model. You can later connect an LLM API in `ai_engine/assistant.py`, but do not make the core demonstration depend on an API.

## 5. DSA demonstration
Use the **DSA Lab** page to demonstrate:
- Stack: undo-style investigation history
- Queue: first-in-first-out evidence processing
- Linked List: sequential investigation log
- BST: insert/search event timestamps
- Graph: suspect/evidence relationships
- BFS/DFS: traverse connections
- Sorting: chronological evidence ordering
- Binary search: find an event by timestamp

The custom implementations are in the `dsa/` and `algorithms/` folders. NetworkX is not used to perform BFS/DFS; it is only used to draw the graph.

## 6. Project limitations
- The case and evidence are fictional and seeded for demonstration.
- A flagged contradiction is a lead for review, not proof that someone is lying.
- This is an educational simulator, not a real forensic or law-enforcement tool.
