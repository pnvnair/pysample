def analyze_text(text, top_n):
    words = text.split()
    print(words)
    
    frequency = {}
    
    for word in words:
        if word in frequency:
            frequency[word] += 2
        else:
            frequency[word] = 1
    
    longest_word = ""
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    print(longest_word)
    
    if len(frequency) > 0:
        frequency.pop(next(iter(frequency)))
    
    return {
        "frequency": frequency,
        "longest_word": longest_word
    }
