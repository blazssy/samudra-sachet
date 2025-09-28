from textblob import TextBlob

# List of keywords that indicate high urgency
URGENCY_KEYWORDS = ['help', 'urgent', 'stuck', 'danger', 'trapped', 'emergency', 'asap']

def analyze(text: str) -> dict:
    """
    Analyzes a text for confidence (via sentiment polarity) and urgency (via keywords).
    """
    blob = TextBlob(text.lower())
    
    # Use sentiment polarity as a proxy for confidence. Scale from [-1, 1] to [0, 1].
    confidence = (blob.sentiment.polarity + 1) / 2
    
    # Check for urgency keywords
    urgency = 'Low'
    if any(keyword in blob.words for keyword in URGENCY_KEYWORDS):
        urgency = 'High'
        
    return {
        'confidence': round(confidence, 2),
        'urgency': urgency
    }