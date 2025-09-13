import random
import time
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import WordNetLemmatizer
import nltk

# Download wordnet for lemmatization
nltk.download('wordnet')
lemmatizer = WordNetLemmatizer()

# ----------------------------
# Step 1: Load chatbot corpus
# ----------------------------
with open('chatbot_corpus.txt', 'r', errors='ignore') as f:
    raw = f.read().lower()

# Simple sentence tokenizer using regex (avoids NLTK punkt)
sent_tokens = re.split(r'[.!?]\s*', raw)
sent_tokens = [s.strip() for s in sent_tokens if s.strip()]

# ----------------------------
# Step 2: Preprocessing
# ----------------------------
def Normalize(text):
    # Tokenize by spaces and lemmatize each word
    return [lemmatizer.lemmatize(token) for token in text.lower().split()]

# ----------------------------
# Step 3: Greetings
# ----------------------------
GREETING_INPUTS = ("hello", "hi", "greetings", "hey", "what's up")
GREETING_RESPONSES = ["Hi! 🙂", "Hello! 👋", "Hey there! 😃", "Greetings! 🙌"]

def greeting(sentence):
    for word in sentence.split():
        if word.lower() in GREETING_INPUTS:
            return random.choice(GREETING_RESPONSES)

# ----------------------------
# Step 4: Generate Response
# ----------------------------
def response(user_response):
    robo_response = ''
    sent_tokens.append(user_response)
    
    TfidfVec = TfidfVectorizer(tokenizer=Normalize, stop_words='english')
    tfidf = TfidfVec.fit_transform(sent_tokens)
    
    vals = cosine_similarity(tfidf[-1], tfidf)
    idx = vals.argsort()[0][-2]
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-2]

    if req_tfidf == 0:
        robo_response = "I am sorry, I don't understand. 🤔"
    else:
        robo_response = sent_tokens[idx]

    sent_tokens.pop()
    return robo_response

# ----------------------------
# Step 5: Chat Loop
# ----------------------------
print("ROBO: Hello! I am your chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == 'bye':
        print("ROBO: Bye! Take care! 👋")
        break
    elif greeting(user_input) is not None:
        print("ROBO:", greeting(user_input))
    else:
        emoji_list = ['🙂','🤖','😃','🤔','👍']
        robo_reply = response(user_input) + ' ' + random.choice(emoji_list)
        time.sleep(random.uniform(0.5, 1.0))  # Simulate typing delay
        print("ROBO:", robo_reply)
