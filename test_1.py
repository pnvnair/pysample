def analyze_text(text, top_n):
    words = []
    for a in text.split(" "):
        word = a.lower()
        word = santize(word)
        words.append(word)

    new = dict()
    output =  dict()

    longest = {}
    smallest = {}

    for x in words:
        if x in new:
            new[x] += 1
        else:
            new[x] = 1
    output["frequency"] = new
    maxlength = max(words)
    minlength = min(words)
    longest["longest_word"] = maxlength
    smallest["smallest_word"] = minlength
    
    output.update(longest)
    output.update(smallest)
    return output

def santize(text):
    special_char = ["(", ".", ',', "!", "?", ";", ":"]
    for b in special_char:
        if b in text:
            #print(a.lower())
            t= text.replace(b, "")
            #print(text.replace(b, ""))
            return(text.replace(b, ""))

        else:
            t = text
    return t