"""
Experiment 08 — LSTM Next-Word Prediction
------------------------------------------
Create prefix sequences, pad, separate X and y,
train embedding + LSTM + softmax.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-08-lstm-next-word-prediction.py
Needs: tensorflow / keras
"""

import numpy as np
from tensorflow.keras.layers import Dense, Embedding, LSTM
from tensorflow.keras.models import Sequential
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import Tokenizer

text = ["I love NLP", "I love Python", "I study NLP", "I study Python"]

tokenizer = Tokenizer()
tokenizer.fit_on_texts(text)
vocab = len(tokenizer.word_index) + 1

sequences = []
for sentence in text:
    tokens = tokenizer.texts_to_sequences([sentence])[0]
    for i in range(1, len(tokens)):
        sequences.append(tokens[: i + 1])

sequences = pad_sequences(sequences, padding="pre")
X = sequences[:, :-1]
y = sequences[:, -1]

model = Sequential(
    [
        Embedding(vocab, 10),
        LSTM(32),
        Dense(vocab, activation="softmax"),
    ]
)
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
model.fit(X, y, epochs=200, verbose=0)

seed = "I love"
tokens = tokenizer.texts_to_sequences([seed])
tokens = pad_sequences(tokens, maxlen=X.shape[1], padding="pre")
prediction = model.predict(tokens, verbose=0)
index = np.argmax(prediction[0])
print("Next word:", tokenizer.index_word.get(index))

# Expected result: NLP or Python may be predicted;
# both occur after "I love".
# Use integer labels with sparse categorical crossentropy;
# training accuracy on tiny data is not generalization.


# --- Hindi adaptation ---
# Replace the English text list above with:
#   text = ["मुझे चाय पसंद है", "मुझे किताब पसंद है", "मुझे चाय पसंद है"]
# and replace the prediction seed with:
#   seed = "मुझे चाय"
