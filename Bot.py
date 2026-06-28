# Название
import telebot
from telebot import types
bot= telebot.TeleBot('8019374338:AAFhSmlfr7iYw44FJfzAGhrn-OHY9h47nLg')

# Обработка команды /start
@bot.message_handler(commands=['start'])
def show_start_menu(message):
    markup= types.ReplyKeyboardMarkup(resize_keyboard=True)
    greet_btn = types.KeyboardButton("👋 Поздороваться")
    markup.add(greet_btn)
    bot.send_message(message.chat.id, "👋 Привет! Я Мария, здесь ты найдешь мои рецепты!", reply_markup=markup)

# Меню с кнопками: Мой канал, Рецепты птицы и т.д.
@bot.message_handler(content_types=['text'])
def show_main_buttons(message):
    if message.text == '👋 Поздороваться':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        btn1 = types.KeyboardButton('Мой канал')
        btn2 = types.KeyboardButton('Рецепты птицы')
        btn3 = types.KeyboardButton('Рецепты выпечки')
        btn4 = types.KeyboardButton('Отзывы')
        btn_back = types.KeyboardButton('🔙 Назад')
        markup.add(btn1, btn2) 
        markup.add(btn3, btn4)
        markup.add(btn_back)
        bot.send_message(message.chat.id, 'Выберите интересуюший пункт❓', reply_markup=markup)

    elif message.text == 'Мой канал':
        bot.send_message(message.chat.id, '[Переходи и подписывайся](https://t.me/kylinari_Mari)', parse_mode='Markdown')

    elif message.text == 'Рецепты выпечки':
        show_pastry_recipes(message)
    
    elif message.text == 'Рецепты птицы':
        show_chicken_recipes(message)

    elif message.text == 'Отзывы':
        bot.send_message(message.chat.id, '[Отзывы 💬](https://t.me/+DfHZbo_GVyQ1NDRi)', parse_mode='Markdown')

    elif message.text =="Кесадилья":
        bot.send_message(message.chat.id, '[Кесадилья](https://t.me/kylinari_Mari/6)', parse_mode='Markdown')

    elif message.text =="Плов":
        bot.send_message(message.chat.id, '[Плов](https://t.me/kylinari_Mari/11)', parse_mode='Markdown')

    elif message.text =="Омлет в лепешке":
        bot.send_message(message.chat.id, '[Омлет в лепешке](https://t.me/kylinari_Mari/23)', parse_mode='Markdown')

    elif message.text =="Курица по-французски":
        bot.send_message(message.chat.id, '[Курица по-французски](https://t.me/kylinari_Mari/26)', parse_mode='Markdown')
    
    elif message.text =="Оладьи":
         bot.send_message(message.chat.id, '[Оладьи](https://t.me/kylinari_Mari/22)', parse_mode='Markdown')

    elif message.text =="Булочки":
         bot.send_message(message.chat.id, '[Булочки](https://t.me/kylinari_Mari/18)', parse_mode='Markdown')
    
    elif message.text =="Блины":
         bot.send_message(message.chat.id, '[Блины](https://t.me/kylinari_Mari/24)', parse_mode='Markdown')
    
    elif message.text =="Сырники":
         bot.send_message(message.chat.id, '[Сырники](https://t.me/kylinari_Mari/33)', parse_mode='Markdown')
    
    elif message.text == '🔙 Назад':
        show_start_menu(message)
#Меню с рецептами птицы
def show_chicken_recipes(message):
        markup= types.ReplyKeyboardMarkup(resize_keyboard=True)
        recipe1 = types.KeyboardButton("Кесадилья")
        recipe2 = types.KeyboardButton("Плов")
        recipe3 = types.KeyboardButton("Омлет в лепешке")
        recipe4 = types.KeyboardButton("Курица по-французски")
        btn_back = types.KeyboardButton("🔙 Назад")
        markup.add(recipe1, recipe2)
        markup.add(recipe3, recipe4)
        markup.add(btn_back)
        bot.send_message(message.chat.id,"Выбери рецепт:", reply_markup=markup)
#Меню с рецептами выпечки
def show_pastry_recipes(message):
        markup= types.ReplyKeyboardMarkup(resize_keyboard=True)
        recipe1 = types.KeyboardButton("Оладьи")
        recipe2 = types.KeyboardButton("Булочки")
        recipe3 = types.KeyboardButton("Блины")
        recipe4 = types.KeyboardButton("Сырники")
        btn_back = types.KeyboardButton("🔙 Назад")
        markup.add(recipe1, recipe2)
        markup.add(recipe3, recipe4)
        markup.add(btn_back)
        bot.send_message(message.chat.id,"Выбери рецепт:", reply_markup=markup)

bot.polling(none_stop=True, interval=0)