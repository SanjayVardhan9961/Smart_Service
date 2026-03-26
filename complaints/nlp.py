
# Words that indicate a negative complaint
NEGATIVE_WORDS = ['bad', 'poor', 'terrible', 'worst', 'horrible',
                  'awful', 'broken', 'rude', 'late', 'wrong', 'damaged']

# Words that indicate a positive or satisfied complaint (rare but possible)
POSITIVE_WORDS = ['good', 'great', 'excellent', 'amazing', 'happy',
                  'satisfied', 'perfect', 'wonderful', 'fantastic']


def sentiment(text):
    """
    Detect sentiment of complaint text.

    Args:
        text: raw complaint string from the user

    Returns:
        'Negative', 'Positive', or 'Neutral' (string)
    """
    text_lower = text.lower()

    # Check negative first — complaints are usually negative
    if any(word in text_lower for word in NEGATIVE_WORDS):
        return 'Negative'

    if any(word in text_lower for word in POSITIVE_WORDS):
        return 'Positive'

    return 'Neutral'
