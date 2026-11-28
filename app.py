from flask import Flask, render_template, jsonify

app = Flask(__name__)

LESSONS = [
    {
        "id": 1,
        "title": "Приветствия",
        "subtitle": "Базовые фразы при встрече",
        "icon": "👋",
        "color": "bg-emerald-500",
        "shadow": "shadow-[0_6px_0_#059669]",
        "xpReward": 25,
        "gemReward": 15,
        "questions": [
            {
                "type": "select",
                "prompt": "Как переводится «Привет»?",
                "options": [
                    {"text": "Hello", "icon": "👋", "speech": "Hello"},
                    {"text": "Goodbye", "icon": "🚪", "speech": "Goodbye"},
                    {"text": "Please", "icon": "🙏", "speech": "Please"},
                    {"text": "Thank you", "icon": "💐", "speech": "Thank you"}
                ],
                "correctIndex": 0
            },
            {
                "type": "listen",
                "prompt": "Нажми на динамик и выбери услышанную фразу",
                "audioText": "Good morning",
                "options": ["Good night", "Good morning", "Good evening", "Goodbye"],
                "correctAnswer": "Good morning"
            },
            {
                "type": "build",
                "prompt": "Переведи: «Как твои дела?»",
                "words": ["you", "How", "old", "are", "is"],
                "correctAnswer": ["How", "are", "you"]
            },
            {
                "type": "select",
                "prompt": "Выбери перевод слова «Спасибо»",
                "options": [
                    {"text": "Sorry", "icon": "😔", "speech": "Sorry"},
                    {"text": "Yes", "icon": "✅", "speech": "Yes"},
                    {"text": "Thank you", "icon": "🎁", "speech": "Thank you"},
                    {"text": "No", "icon": "❌", "speech": "No"}
                ],
                "correctIndex": 2
            },
            {
                "type": "build",
                "prompt": "Переведи: «Меня зовут Алекс»",
                "words": ["Alex", "name", "My", "your", "is"],
                "correctAnswer": ["My", "name", "is", "Alex"]
            },
            {
                "type": "listen",
                "prompt": "Что произносит диктор?",
                "audioText": "Nice to meet you",
                "options": ["Nice to meet you", "See you later", "Where are you from", "I am fine"],
                "correctAnswer": "Nice to meet you"
            }
        ]
    },
    {
        "id": 2,
        "title": "Еда и напитки",
        "subtitle": "Заказ в кафе и продукты",
        "icon": "🍕",
        "color": "bg-sky-500",
        "shadow": "shadow-[0_6px_0_#0284c7]",
        "xpReward": 30,
        "gemReward": 20,
        "questions": [
            {
                "type": "select",
                "prompt": "Выбери слово «Яблоко»",
                "options": [
                    {"text": "Banana", "icon": "🍌", "speech": "Banana"},
                    {"text": "Apple", "icon": "🍎", "speech": "Apple"},
                    {"text": "Bread", "icon": "🍞", "speech": "Bread"},
                    {"text": "Milk", "icon": "🥛", "speech": "Milk"}
                ],
                "correctIndex": 1
            },
            {
                "type": "build",
                "prompt": "Переведи: «Я хочу кофе, пожалуйста»",
                "words": ["coffee", "tea", "I", "please", "want"],
                "correctAnswer": ["I", "want", "coffee", "please"]
            },
            {
                "type": "listen",
                "prompt": "Прослушай и выбери правильный вариант",
                "audioText": "Water and bread",
                "options": ["Milk and sugar", "Coffee and cake", "Water and bread", "Tea and lemon"],
                "correctAnswer": "Water and bread"
            },
            {
                "type": "select",
                "prompt": "Что такое «Breakfast»?",
                "options": [
                    {"text": "Ужин", "icon": "🌙", "speech": "Dinner"},
                    {"text": "Обед", "icon": "☀️", "speech": "Lunch"},
                    {"text": "Перекус", "icon": "🥨", "speech": "Snack"},
                    {"text": "Завтрак", "icon": "🍳", "speech": "Breakfast"}
                ],
                "correctIndex": 3
            },
            {
                "type": "build",
                "prompt": "Переведи: «Эта пицца очень вкусная»",
                "words": ["delicious", "This", "is", "pizza", "very", "cold"],
                "correctAnswer": ["This", "pizza", "is", "very", "delicious"]
            },
            {
                "type": "listen",
                "prompt": "Что заказал клиент?",
                "audioText": "Two cups of green tea",
                "options": ["Two cups of green tea", "One cup of black coffee", "Three glasses of water", "Two bottles of juice"],
                "correctAnswer": "Two cups of green tea"
            }
        ]
    },
    {
        "id": 3,
        "title": "Путешествия",
        "subtitle": "Аэропорт, отель и навигация",
        "icon": "✈️",
        "color": "bg-violet-500",
        "shadow": "shadow-[0_6px_0_#7c3aed]",
        "xpReward": 35,
        "gemReward": 20,
        "questions": [
            {
                "type": "select",
                "prompt": "Где здесь «Паспорт»?",
                "options": [
                    {"text": "Ticket", "icon": "🎫", "speech": "Ticket"},
                    {"text": "Luggage", "icon": "🧳", "speech": "Luggage"},
                    {"text": "Passport", "icon": "🛂", "speech": "Passport"},
                    {"text": "Map", "icon": "🗺️", "speech": "Map"}
                ],
                "correctIndex": 2
            },
            {
                "type": "build",
                "prompt": "Переведи: «Где находится отель?»",
                "words": ["hotel", "Where", "the", "is", "airport"],
                "correctAnswer": ["Where", "is", "the", "hotel"]
            },
            {
                "type": "listen",
                "prompt": "Прослушай фразу",
                "audioText": "I need a taxi",
                "options": ["I have a car", "I need a taxi", "Where is the bus", "Take the train"],
                "correctAnswer": "I need a taxi"
            },
            {
                "type": "select",
                "prompt": "Выбери слово «Самолет»",
                "options": [
                    {"text": "Train", "icon": "🚆", "speech": "Train"},
                    {"text": "Ship", "icon": "🚢", "speech": "Ship"},
                    {"text": "Airplane", "icon": "✈️", "speech": "Airplane"},
                    {"text": "Bicycle", "icon": "🚲", "speech": "Bicycle"}
                ],
                "correctIndex": 2
            },
            {
                "type": "build",
                "prompt": "Переведи: «Один билет до Лондона»",
                "words": ["London", "One", "from", "ticket", "to"],
                "correctAnswer": ["One", "ticket", "to", "London"]
            },
            {
                "type": "listen",
                "prompt": "Выбери услышанное предложение",
                "audioText": "Turn left at the station",
                "options": ["Turn right at the bank", "Go straight ahead", "Turn left at the station", "Stop near the park"],
                "correctAnswer": "Turn left at the station"
            }
        ]
    },
    {
        "id": 4,
        "title": "Семья и друзья",
        "subtitle": "Родственники и общение",
        "icon": "👨‍👩‍👧‍👦",
        "color": "bg-amber-500",
        "shadow": "shadow-[0_6px_0_#d97706]",
        "xpReward": 40,
        "gemReward": 25,
        "questions": [
            {
                "type": "select",
                "prompt": "Как переводится «Брат»?",
                "options": [
                    {"text": "Sister", "icon": "👧", "speech": "Sister"},
                    {"text": "Brother", "icon": "👦", "speech": "Brother"},
                    {"text": "Father", "icon": "👨", "speech": "Father"},
                    {"text": "Mother", "icon": "👩", "speech": "Mother"}
                ],
                "correctIndex": 1
            },
            {
                "type": "build",
                "prompt": "Переведи: «Она моя лучшая подруга»",
                "words": ["friend", "She", "best", "is", "my", "He"],
                "correctAnswer": ["She", "is", "my", "best", "friend"]
            },
            {
                "type": "listen",
                "prompt": "Прослушай фразу о семье",
                "audioText": "We have a big family",
                "options": ["We have a big family", "They live in a small house", "My parents are doctors", "I love my little sister"],
                "correctAnswer": "We have a big family"
            },
            {
                "type": "select",
                "prompt": "Выбери перевод слова «Родители»",
                "options": [
                    {"text": "Children", "icon": "🧒", "speech": "Children"},
                    {"text": "Friends", "icon": "🤝", "speech": "Friends"},
                    {"text": "Parents", "icon": "👫", "speech": "Parents"},
                    {"text": "Neighbors", "icon": "🏘️", "speech": "Neighbors"}
                ],
                "correctIndex": 2
            },
            {
                "type": "build",
                "prompt": "Переведи: «Я люблю свою семью»",
                "words": ["family", "love", "I", "my", "our"],
                "correctAnswer": ["I", "love", "my", "family"]
            },
            {
                "type": "listen",
                "prompt": "Что сказал диктор?",
                "audioText": "My brother lives in New York",
                "options": ["My sister works in Paris", "My brother lives in New York", "My father is at home", "My friend speaks English"],
                "correctAnswer": "My brother lives in New York"
            }
        ]
    },
    {
        "id": 5,
        "title": "Повседневные дела",
        "subtitle": "Работа, хобби и режим дня",
        "icon": "⚡",
        "color": "bg-rose-500",
        "shadow": "shadow-[0_6px_0_#e11d48]",
        "xpReward": 50,
        "gemReward": 30,
        "questions": [
            {
                "type": "select",
                "prompt": "Выбери действие «Читать книгу»",
                "options": [
                    {"text": "Write a letter", "icon": "✍️", "speech": "Write a letter"},
                    {"text": "Read a book", "icon": "📖", "speech": "Read a book"},
                    {"text": "Watch TV", "icon": "📺", "speech": "Watch TV"},
                    {"text": "Listen to music", "icon": "🎧", "speech": "Listen to music"}
                ],
                "correctIndex": 1
            },
            {
                "type": "build",
                "prompt": "Переведи: «Я учу английский каждый день»",
                "words": ["every", "English", "I", "day", "learn", "night"],
                "correctAnswer": ["I", "learn", "English", "every", "day"]
            },
            {
                "type": "listen",
                "prompt": "Прослушай и выбери правильный перевод",
                "audioText": "I work from home",
                "options": ["I go to school", "I work from home", "I sleep very well", "I cook dinner now"],
                "correctAnswer": "I work from home"
            },
            {
                "type": "select",
                "prompt": "Что означает «To sleep»?",
                "options": [
                    {"text": "Бегать", "icon": "🏃", "speech": "To run"},
                    {"text": "Готовить", "icon": "👨‍🍳", "speech": "To cook"},
                    {"text": "Спать", "icon": "😴", "speech": "To sleep"},
                    {"text": "Работать", "icon": "💻", "speech": "To work"}
                ],
                "correctIndex": 2
            },
            {
                "type": "build",
                "prompt": "Переведи: «Мы играем в игры вечером»",
                "words": ["evening", "We", "games", "in", "play", "the"],
                "correctAnswer": ["We", "play", "games", "in", "the", "evening"]
            },
            {
                "type": "listen",
                "prompt": "Финальное аудирование! Что сказано?",
                "audioText": "Practice makes perfect",
                "options": ["Time is money", "Practice makes perfect", "Never give up", "Better late than never"],
                "correctAnswer": "Practice makes perfect"
            }
        ]
    }
]

LEADERBOARD_BOTS = [
    {"id": "b1", "name": "Анна К.", "avatar": "🦊", "xp": 420},
    {"id": "b2", "name": "Максим Д.", "avatar": "🐺", "xp": 345},
    {"id": "b3", "name": "Елена В.", "avatar": "🦉", "xp": 260},
    {"id": "b4", "name": "Дмитрий С.", "avatar": "🐼", "xp": 180},
    {"id": "b5", "name": "София М.", "avatar": "🐱", "xp": 95},
    {"id": "b6", "name": "Игорь Т.", "avatar": "🐸", "xp": 40}
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/data")
def get_data():
    return jsonify({
        "lessons": LESSONS,
        "bots": LEADERBOARD_BOTS
    })

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)