# Word Frequency Counter

text = """Nepal is a beautiful country. Nepal has Mount Everest. 
Everest is the highest mountain in the world. Many tourists 
visit Nepal every year to see Everest and other mountains. 
Nepal is known for its mountains and natural beauty."""

def word_frequency(text):
    text = text.lower()
    
    for char in ".,!?;:":
        text = text.replace(char, "")
    
    words = text.split()
    
    word_count = {}
    
    for word in words:
        if word in word_count:
            word_count[word] = word_count[word] + 1
        else:
            word_count[word] = 1
    
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    
    return sorted_words[:3]

top_words = word_frequency(text)

print("Top 3 words:")
for word, count in top_words:
    print(f"{word} - {count} times")