def highlight_text(text, query):
    keywords = query.lower().split()

    for word in keywords:
        if len(word) > 3:
            text = text.replace(word, f"**{word}**")
            text = text.replace(word.capitalize(), f"**{word.capitalize()}**")

    return text