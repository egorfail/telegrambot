import telebot

# Замените 'YOUR_BOT_TOKEN' на реальный токен, полученный от @BotFather
API_TOKEN = 7752836644:AAE6ocdXl3NQy_SUDnTfSY_J2vROq_Jffes
bot = telebot.TeleBot(API_TOKEN)

# Словарь для хранения данных пользователей
user_data = {}

# Обработчик команд /start и /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    user_id = message.from_user.id
    user_data[user_id] = {}  # Создаем запись для пользователя
    
    bot.reply_to(message, "Привет! Давай познакомимся поближе.")
    
    # Сразу спрашиваем имя
    msg = bot.send_message(message.chat.id, "Как тебя зовут? (Имя)")
    bot.register_next_step_handler(msg, process_firstname)

def process_firstname(message):
    user_id = message.from_user.id
    user_data[user_id]['first_name'] = message.text
    
    # Спрашиваем фамилию
    msg = bot.send_message(message.chat.id, "Какая у тебя фамилия?")
    bot.register_next_step_handler(msg, process_lastname)

def process_lastname(message):
    user_id = message.from_user.id
    user_data[user_id]['last_name'] = message.text
    
    # Спрашиваем отчество
    msg = bot.send_message(message.chat.id, "А отчество? (Если нет - напиши 'нет')")
    bot.register_next_step_handler(msg, process_middlename)

def process_middlename(message):
    user_id = message.from_user.id
    user_data[user_id]['middle_name'] = message.text if message.text.lower() != 'нет' else 'Не указано'
    
    # Спрашиваем увлечения
    msg = bot.send_message(message.chat.id, "Расскажи о своих увлечениях и хобби:")
    bot.register_next_step_handler(msg, process_hobbies)

def process_hobbies(message):
    user_id = message.from_user.id
    user_data[user_id]['hobbies'] = message.text
    
    # Формируем и выводим итоговое сообщение
    user_info = user_data[user_id]
    summary = f"""
📋 Вот что я узнал о тебе:

👤 Имя: {user_info['first_name']}
📖 Фамилия: {user_info['last_name']}
🔸 Отчество: {user_info['middle_name']}
🎯 Увлечения: {user_info['hobbies']}

Приятно познакомиться! 😊
    """
    
    bot.send_message(message.chat.id, summary)
    
    # Очищаем данные пользователя после завершения
    del user_data[user_id]

# Обработчик для любых других сообщений
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "Напиши /start чтобы начать знакомство!")

# Запускаем бота
if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling()
