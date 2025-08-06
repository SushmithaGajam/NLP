import spacy
from textblob import TextBlob

nlp = spacy.load("en_core_web_sm")

def analyze_text(text):
    feedback = []

    doc = nlp(text)
    corrected_text = TextBlob(text).correct()

    for sent in doc.sents:
        sentence_issues = []

        # Sentence too long
        if len(sent) > 25:
            sentence_issues.append("Sentence is too long; consider breaking it up.")

        # Passive voice detection
        if any(tok.dep_ == "auxpass" for tok in sent):
            sentence_issues.append("Avoid passive voice for stronger writing.")

        # Sentiment check
        sentiment = TextBlob(sent.text).sentiment
        if sentiment.polarity < -0.5:
            sentence_issues.append("This sentence may sound too negative.")
        elif sentiment.polarity > 0.5:
            sentence_issues.append("This sentence may be overly positive or informal.")

        if sentence_issues:
            feedback.append({
                "sentence": sent.text.strip(),
                "issues": sentence_issues
            })

    return {
        "original_text": text,
        "corrected_text": str(corrected_text),
        "sentence_feedback": feedback
    }

# Example use
if __name__ == "_main_":
    student_text = "Your new assignment text here."
    result = analyze_text(student_text)

    print("Original Text:")
    print(result["original_text"])
    print("\nSpelling & Grammar Suggestions:")
    print(result["corrected_text"])
    print("\nDetailed Feedback:")
    for item in result["sentence_feedback"]:
        print(f"\nSentence: {item['sentence']}")
        for issue in item['issues']:
            print(f" - {issue}")