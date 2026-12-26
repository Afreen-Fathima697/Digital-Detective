
import re

STOP_WORDS = {
    "the", "and", "for", "are", "was", "were", "who",
    "what", "where", "when", "with", "from", "that",
    "this", "has", "have", "had", "does", "did", "near",
    "about", "connected", "related", "show", "find"
}


def words(text):
    return set(re.findall(r"[a-zA-Z]{3,}", text.lower())) - STOP_WORDS


def summarize_text(text):
    """Offline extractive summary."""
    sentences = [
        s.strip()
        for s in re.split(r"(?<=[.!?])\s+", text)
        if s.strip()
    ]

    if not sentences:
        return "No statement text is available."

    keywords = {
        "saw", "heard", "near", "before", "after",
        "entered", "left", "door", "room", "time",
        "access", "key", "camera", "security"
    }

    scored = []
    for sentence in sentences:
        sentence_words = words(sentence)
        score = len(sentence_words & keywords)
        scored.append((score, sentence))

    scored.sort(key=lambda item: item[0], reverse=True)
    return " ".join(s for _, s in scored[:2])


def extract_time_mentions(text):
    return re.findall(
        r"\b(?:[01]?\d|2[0-3]):[0-5]\d\s*(?:AM|PM)?\b",
        text,
        flags=re.I
    )


def find_possible_contradictions(statements):
    """Flags possible time conflicts for human review."""
    findings = []

    for i in range(len(statements)):
        for j in range(i + 1, len(statements)):
            a, b = statements[i], statements[j]

            common = words(a) & words(b)
            ta = extract_time_mentions(a)
            tb = extract_time_mentions(b)

            if common and ta and tb and ta[0].lower() != tb[0].lower():
                findings.append({
                    "statement_a": a,
                    "statement_b": b,
                    "reason": (
                        f"Different time references detected: "
                        f"{ta[0]} vs {tb[0]}. Review the context."
                    )
                })

    return findings


def answer_question(question, case):
    """Offline evidence-grounded assistant."""

    q = question.lower()
    qwords = words(question)

    evidence = case.get("evidence", [])
    suspects = case.get("suspects", [])
    events = case.get("events", [])

    # Handle questions about people or suspects at a location.
    if any(term in q for term in ("who", "suspect", "connected", "related")):
        matching = []

        for item in evidence:
            related = item.get("related", [])
            description = item.get("description", "")

            if any(
                location in q
                for location in (
                    "east gallery", "security control room",
                    "museum exit", "exhibition hall"
                )
            ):
                if any(location in q for location in (
                    "east gallery", "security control room",
                    "museum exit", "exhibition hall"
                )):
                    if any(
                        location in q and location in " ".join(related + [description]).lower()
                        for location in (
                            "east gallery", "security control room",
                            "museum exit", "exhibition hall"
                        )
                    ):
                        matching.append(item)

        if matching:
            lines = ["People and records connected to your question:"]

            for item in matching:
                people = [
                    name for name in item.get("related", [])
                    if any(s["name"] == name for s in suspects)
                ]

                if people:
                    lines.append(
                        f"- {', '.join(people)} — {item['title']}."
                    )

            if len(lines) == 1:
                lines.append("No named suspects were directly identified.")

            lines.append(
                "Connections are investigation leads, not proof of guilt."
            )
            return "\n".join(lines)

    # Search evidence using matching keywords.
    ranked = []

    for item in evidence:
        searchable = (
            item.get("title", "") + " " +
            item.get("description", "") + " " +
            item.get("source", "") + " " +
            " ".join(item.get("related", []))
        )

        score = len(qwords & words(searchable))

        if score:
            ranked.append((score, item))

    ranked.sort(key=lambda item: item[0], reverse=True)

    # Search timeline events if no evidence matched.
    if not ranked:
        event_matches = []

        for event in events:
            searchable = event.get("event", "") + " " + event.get("source", "")
            score = len(qwords & words(searchable))

            if score:
                event_matches.append((score, event))

        event_matches.sort(key=lambda item: item[0], reverse=True)

        if event_matches:
            lines = ["Relevant timeline events:"]

            for _, event in event_matches[:3]:
                lines.append(
                    f"- {event['time']}: {event['event']}"
                )

            return "\n".join(lines)

        return (
            "I couldn't find a direct match in the current case records. "
            "Try asking about a suspect, location, evidence record, or time."
        )

    lines = ["I found these relevant case records:"]

    for _, item in ranked[:3]:
        lines.append(
            f"- {item['title']}: {item['description']}"
        )

    lines.append("These records are leads to review, not proof of guilt.")

    return "\n".join(lines)
