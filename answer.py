from collections import defaultdict
import heapq

def top_10_words(file_path):
    word_count = defaultdict(int)

    # Read file line by line
    with open(file_path, "r") as file:
        for line in file:
            words = line.strip().split()

            for word in words:
                word_count[word] += 1

    # Get top 10 most frequent words
    top_words = heapq.nlargest(10, word_count.items(), key=lambda x: x[1])

    return top_words


file_path = "words.txt"
#  we here add the file path 


result = top_10_words(file_path)

print("Top 10 Most Frequent Words:")
for word, count in result:
    print(word, ":", count)