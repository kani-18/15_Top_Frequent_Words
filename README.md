# 15_Top_Frequent_Words
# Top 10 Most Frequent Words (Python Implementation)

## Problem Statement

Given a file containing **millions of words**, the task is to determine the **top 10 most frequent words** efficiently without loading the entire dataset into memory.

---

# Algorithm

1. Open the file containing words.
2. Read the file **line by line** to handle very large datasets efficiently.
3. Maintain a **dictionary (`word_count`)** to store word frequencies.
4. For each word:

   * Remove extra spaces or newline characters.
   * Increment its count in the dictionary.
5. After counting all words, use a **heap** or sorting method to find the **top 10 words with the highest frequency**.
6. Return or print the top 10 frequent words.



# Data Structures Used

## 1. Dictionary (`dict` / `defaultdict`)

Stores the frequency of each word.

Example:

```
{
  "apple": 5,
  "banana": 3,
  "orange": 2
}
```

Advantages:

* Fast insertion
* Fast lookup
* Average time complexity **O(1)**

---

## 2. Heap (`heapq`)

Used to efficiently retrieve the **top 10 frequent words**.



Example operation:

```
heapq.nlargest(10, word_count.items())
```

---

# Time Complexity

Let:

```
N = total number of words
U = number of unique words
```

### Word Counting

Each word is processed once:

```
O(N)
```

### Heap Operation

Finding top 10 elements:

```
O(U log 10) ≈ O(U) as log 10 is constant 

```

### Total Time Complexity

```
O(N)
```

---

# Space Complexity

The dictionary stores frequency of unique words:

```
O(U) for the heap
```

Where **U = number of unique words**.


