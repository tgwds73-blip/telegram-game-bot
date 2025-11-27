import telebot
from telebot import types
import json
import os
import time

bot = telebot.TeleBot('8456295069:AAGz48djuL19fYnn9FCz8DgJRQgIO6rLlq0')

# Хранилище заказов
ORDERS_FILE = 'orders.json'
user_states = {}


def load_orders():
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Исправляем старые заказы
            for order in data:
                if 'order_size' in order and 'size' not in order:
                    order['size'] = order['order_size']
            return data
    return []


def save_orders():
    with open(ORDERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(orders, f, ensure_ascii=False, indent=2)


orders = load_orders()


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "БОТ КАНАЛА: REPACK @FERWESGAMES\n /HELP И ВЫ УВИДИТЕ КОМАНДЫ")


@bot.message_handler(commands=['help'])
def help_cmd(message):
    help_text = """🆘 ПОМОЩЬ ПО БОТУ:

🎮 КОМАНДЫ:
/start - ЗАПУСК БОТА
/help - СПРАВКА
/neworder - ЗАКАЗАТЬ РЕПАК
/orders - ПОСМОТРЕТЬ ЖЕЛАЕМЫЕ ЗАКАЗЫ

🎯 КАК ПОЛЬЗОВАТЬСЯ:
НАПИШИТЕ НАЗВАНИЕ ИГРЫ И БОТ ОТВЕТИТ ФАЙЛАМИ, ЕСЛИ ОН НЕ ОТПРАВИЛ ФАЙЛЫ ТО ИГРЫ ЕЩЕ НЕТ В БОТЕ

📞 ТЕХПОДДЕРЖКА: @F3TRE1S

📢 КАНАЛ: @FERWESGAMES"""
    bot.send_message(message.chat.id, help_text)


@bot.message_handler(commands=['neworder'])
def new_order(message):
    user_states[message.chat.id] = 'waiting_game_name'
    bot.send_message(message.chat.id, "📝 НАЗВАНИЕ ИГРЫ КОТОРЫЮ ВЫ ХОТИТЕ:")


@bot.message_handler(commands=['orders'])
def show_orders(message):
    if not orders:
        bot.send_message(message.chat.id, "📭 ЗАКАЗОВ ПОКА ЧТО НЕТ")
        return

    for order in orders:
        # Исправляем для старых заказов
        size = order.get('size', order.get('order_size', 'Не указан'))
        text = f"🎮 Игра: {order['game']}\n💾 Размер: {size}\n❤️ Лайков: {order['likes']}"

        markup = types.InlineKeyboardMarkup()
        like_btn = types.InlineKeyboardButton(f"❤️ ({order['likes']})", callback_data=f"like_{order['id']}")
        markup.add(like_btn)

        bot.send_message(message.chat.id, text, reply_markup=markup)


@bot.message_handler(func=lambda message: user_states.get(message.chat.id) == 'waiting_game_name')
def get_game_name(message):
    user_states[message.chat.id] = {'game': message.text, 'state': 'waiting_size'}
    bot.send_message(message.chat.id, "💾 РАЗМЕР ВАШЕГО ЗАКАЗА (GB):")


@bot.message_handler(func=lambda message: user_states.get(message.chat.id) and user_states[message.chat.id].get(
    'state') == 'waiting_size')
def get_game_size(message):
    user_data = user_states[message.chat.id]

    order = {
        'id': len(orders) + 1,
        'game': user_data['game'],
        'size': message.text,
        'likes': 0,
        'user_id': message.chat.id
    }
    orders.append(order)
    save_orders()

    del user_states[message.chat.id]
    bot.send_message(message.chat.id, "✅ НА РАССМОТРЕНИЕ /orders ЧТО БЫ ПОСМОТРЕТЬ ЗАКАЗЫ")


@bot.callback_query_handler(func=lambda call: call.data.startswith('like_'))
def like_order(call):
    order_id = int(call.data.split('_')[1])

    for order in orders:
        if order['id'] == order_id:
            order['likes'] += 1
            save_orders()

            size = order.get('size', order.get('order_size', 'Не указан'))
            text = f"🎮 Игра: {order['game']}\n💾 Размер: {size}\n❤️ Лайков: {order['likes']}"
            markup = types.InlineKeyboardMarkup()
            like_btn = types.InlineKeyboardButton(f"❤️ ({order['likes']})", callback_data=f"like_{order['id']}")
            markup.add(like_btn)

            bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)
            break


@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    text = message.text.lower()

    # Старые игры
    if 'nier automata' in text or 'ниер автомата' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ NIER AUTOMATA")
            for msg_id in range(164, 174):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'little nightmares 3' in text or 'литл найтмерс 3' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ LITTLE NIGHTMARES 3")
            for msg_id in range(175, 183):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'rock star life simulator' in text or 'рокстар лайф симулятор' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ROCK STAR LIFE SIMULATOR")
            for msg_id in range(184, 187):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'system shock 2 remaster' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ SYSTEM SHOCK 2 REMASTER")
            for msg_id in range(187, 193):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'gta san andreas' in text or 'гта сан андреас' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GTA SAN ANDREAS")
            for msg_id in range(193, 197):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'uber soldier' in text or 'убер солдаер' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ UBER SOLDIER")
            for msg_id in range(197, 202):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'palworld' in text or 'палворлд' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ PALWORLD")
            for msg_id in range(202, 217):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'scorn' in text or 'скорн' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ SCORN")
            for msg_id in range(217, 228):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'one shot' in text or 'ван шот' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ONE SHOT")
            for msg_id in range(228, 232):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'jewel match' in text or 'джевел матч' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ JEWEL MATCH")
            for msg_id in range(234, 237):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'far cry 5' in text or 'фар край 5' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FAR CRY 5")
            for msg_id in range(242, 255):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    # Новые игры
    elif 'red dead redemption 2' in text or 'ред дэд редемпшен 2' in text or 'рдр2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ RED DEAD REDEMPTION 2")
            for msg_id in range(428, 486):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'spiderman remastered' in text or 'спайдермен ремастер' in text or 'человек паук ремастер' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ SPIDER-MAN REMASTERED")
            for msg_id in range(486, 517):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'no im not a human' in text or 'я не человек' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ NO, I'M NOT A HUMAN")
            for msg_id in range(517, 521):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'call of duty ww2' in text or 'cod ww2' in text or 'код вв2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ CALL OF DUTY WW2")
            for msg_id in range(521, 542):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'red dead redemption 1' in text or 'рдр1' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ RED DEAD REDEMPTION 1")
            for msg_id in range(542, 549):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'plants vs zombies' in text or 'растения против зомби' in text or 'пвз' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ PLANTS VS ZOMBIES")
            for msg_id in range(549, 552):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'elden ring' in text or 'элден ринг' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ELDEN RING")
            for msg_id in range(552, 588):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'quasimorph' in text or 'квазиморф' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ QUASIMORPH")
            for msg_id in range(589, 592):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'dead island 2' in text or 'деад исланд 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ DEAD ISLAND 2")
            for msg_id in range(592, 618):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'goat simulator' in text or 'гоат симулятор' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GOAT SIMULATOR")
            for msg_id in range(618, 622):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'finding frankie' in text or 'файндинг франки' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FINDING FRANKIE")
            for msg_id in range(622, 627):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'sally face' in text or 'сали фейс' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ SALLY FACE")
            for msg_id in range(628, 633):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'the forest' in text or 'зе лес' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ THE FOREST")
            for msg_id in range(633, 636):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'far cry 4' in text or 'фар край 4' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FAR CRY 4")
            for msg_id in range(636, 652):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'bendy and the ink machine' in text or 'бенди' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ BENDY AND THE INK MACHINE")
            for msg_id in range(652, 655):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'caves of qud' in text or 'кейвс оф куд' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ CAVES OF QUD")
            for msg_id in range(655, 658):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'cyberpunk' in text or 'киберпанк' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ CYBERPUNK 2077")
            for msg_id in range(658, 705):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'gta 5' in text or 'гта 5' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GTA 5")
            for msg_id in range(705, 743):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'styx' in text or 'стикс' in text or 'хойка' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ STYX")
            for msg_id in range(743, 748):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'friday night funkin' in text or 'фнаф' in text or 'фнаф' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FRIDAY NIGHT FUNKIN")
            for msg_id in range(748, 751):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'dying light' in text or 'дайинг лайт' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ DYING LIGHT")
            for msg_id in range(751, 776):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'borderlands 2' in text or 'бордерлендс 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ BORDERLANDS 2")
            for msg_id in range(776, 783):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'far cry 3' in text or 'фар край 3' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FAR CRY 3")
            for msg_id in range(783, 788):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'resident evil revelations 2' in text or 'резидент эвил revelations 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ RESIDENT EVIL REVELATIONS 2")
            for msg_id in range(788, 799):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'gta 4' in text or 'гта 4' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GTA 4")
            for msg_id in range(799, 811):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'my gaming club' in text or 'май гейминг клаб' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ MY GAMING CLUB")
            for msg_id in range(811, 814):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'orion sandbox' in text or 'орион сандбокс' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ORION SANDBOX")
            for msg_id in range(814, 817):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'cuphead' in text or 'капхед' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ CUPHEAD")
            for msg_id in range(817, 822):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'beholder' in text or 'бехолдер' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ BEHOLDER")
            for msg_id in range(823, 826):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'resident evil village' in text or 'резидент эвил вилладж' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ RESIDENT EVIL VILLAGE")
            for msg_id in range(826, 846):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'the spike' in text or 'зе спайк' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ THE SPIKE")
            for msg_id in range(846, 853):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'slim rancher' in text or 'слим раучер' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ SLIM RANCHER")
            for msg_id in range(853, 858):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'garrys mod' in text or 'гарис мод' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GARRY'S MOD")
            for msg_id in range(858, 861):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'beamng drive' in text or 'бименджи драйв' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ BEAMNG.DRIVE")
            for msg_id in range(861, 874):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'payday the heist' in text or 'пейдей' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ PAYDAY: THE HEIST")
            for msg_id in range(876, 880):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'dark souls 3' in text or 'дарк соулс 3' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ DARK SOULS 3")
            for msg_id in range(880, 895):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'prototype 1' in text or 'прототип 1' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ PROTOTYPE 1")
            for msg_id in range(895, 902):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'gta vice city stories' in text or 'гта вайс сити сторис' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ GTA VICE CITY STORIES")
            for msg_id in range(902, 905):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'teardown' in text or 'тирдаун' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ TEARDOWN")
            for msg_id in range(906, 913):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'antonblast' in text or 'антонбласт' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ANTONBLAST")
            for msg_id in range(913, 916):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'fifa 17' in text or 'фифа 17' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FIFA 17")
            for msg_id in range(916, 932):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'minecraft' in text or 'майнкрафт' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ MINECRAFT")
            for msg_id in range(932, 936):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'stray' in text or 'страй' in text or 'кот' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ STRAY")
            for msg_id in range(936, 942):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'mafia 2' in text or 'мафия 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ MAFIA 2")
            for msg_id in range(942, 948):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'five nights at freddys' in text or 'фнаф' in text or 'фредди' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ FIVE NIGHTS AT FREDDY'S")
            for msg_id in range(948, 951):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'hitman blood money' in text or 'хитман блад мани' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ HITMAN: BLOOD MONEY")
            for msg_id in range(951, 961):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'hitman 2016' in text or 'хитман 2016' in text or 'хитман 1' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ HITMAN 2016")
            for msg_id in range(962, 986):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'witcher 3' in text or 'ведьмак 3' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ THE WITCHER 3")
            for msg_id in range(986, 1006):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'hard time 3' in text or 'хард тайм 3' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ HARD TIME 3")
            for msg_id in range(1006, 1010):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'watch dogs 2' in text or 'вотч догс 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ WATCH DOGS 2")
            for msg_id in range(1010, 1028):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'assassins creed' in text or 'ассасин крид' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ ASSASSIN'S CREED")
            for msg_id in range(1028, 1034):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'world box' in text or 'ворлд бокс' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ WORLD BOX")
            for msg_id in range(1036, 1041):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'streets of rogue 2' in text or 'стритс оф рог 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ STREETS OF ROGUE 2")
            for msg_id in range(1041, 1044):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'prototype 2' in text or 'прототип 2' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ PROTOTYPE 2")
            for msg_id in range(1044, 1051):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'metro 2033' in text or 'метро 2033' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ METRO 2033 REDUX")
            for msg_id in range(1051, 1057):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'mysided' in text or 'мисайд' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ MYSIDED")
            for msg_id in range(1057, 1060):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")

    elif 'hollow knight' in text or 'холлоу найт' in text:
        try:
            bot.send_message(message.chat.id, "🎮 ОТПРАВКА ФАЙЛОВ HOLLOW KNIGHT")
            for msg_id in range(1060, 1063):
                bot.copy_message(message.chat.id, -1003421344618, msg_id)
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ ОШИБКА: {e}")


print("🔄 Бот запущен...")
bot.polling(none_stop=True)