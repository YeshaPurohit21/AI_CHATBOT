from nltk.chat.util import Chat, reflections

pairs = [
    [r"(hi|hello)", ["Hello there!", "Hi! How can I help you?"]],
    [r"what is your name\?", ["I'm CodTechBot."]],
    [r"how are you\?", ["I'm doing great, thank you!"]],
    [r"bye", ["Goodbye!"]]
]

chat = Chat(pairs, reflections)
chat.converse()
