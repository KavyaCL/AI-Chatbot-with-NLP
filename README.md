
# 🤖 AI Chatbot using Python, NLTK, and Scikit-learn

This is a simple **rule-based + TF-IDF similarity chatbot** built in Python.  
It can greet users, understand basic queries using **cosine similarity** on a text corpus, and respond with relevant sentences.  

---

## 📌 Features
- Preprocesses text using **lemmatization (WordNet)**.  
- Handles **greetings** with predefined responses.  
- Uses **TF-IDF + Cosine Similarity** to find the most relevant reply from a given corpus.  
- Adds random **emojis** to make conversations more engaging.  
- Simulates human-like delay with `time.sleep()`.  

---
## 📂 Files

* `chatbot.py` → Main chatbot code
* `chatbot_corpus.txt` → Text corpus file (used as chatbot knowledge base)
* `requirements.txt` → Required Python packages
* `README.md` → Documentation

---

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/AI-Chatbot.git
   cd AI-Chatbot
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the chatbot:

   ```bash
   python chatbot.py
   ```

4. Start chatting:

   ```
   ROBO: Hello! I am your chatbot. Type 'bye' to exit.
   You: hi
   ROBO: Hello! 👋
   You: what is AI?
   ROBO: [Relevant answer from corpus] 🙂
   ```

---

## 📖 Example Corpus (`chatbot_corpus.txt`)

You can create a simple text file as the knowledge base, e.g.:

```
Artificial Intelligence is the simulation of human intelligence by machines.
Machine learning is a subset of AI that focuses on learning from data.
Natural Language Processing helps computers understand human language.
Chatbots are AI systems that can interact with users using text or voice.
```

---

## 🚀 Future Improvements

* Add **intent classification** using ML models.
* Integrate with a **GUI** or **web application**.
* Expand corpus for more intelligent conversations.

---


