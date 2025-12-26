import telebot
from pyexpat.errors import messages
from telebot import types

bot = telebot.TeleBot('7917076794:AAGfpyB5YKVvQflvOGgezkKruoZx21I7LW4')

@bot.message_handler(commands=['start'])
def button(message):
    markup = types.InlineKeyboardMarkup()
    bt1 = types.InlineKeyboardButton('👤Профиль', callback_data='1')
    bt2 = types.InlineKeyboardButton('💝‍Модели', callback_data='2')
    markup.row(bt1, bt2)
    bt3 = types.InlineKeyboardButton('ℹ️Информация', callback_data='3')
    markup.row(bt3)
    bt4 = types.InlineKeyboardButton('💬Поддержка', callback_data='4')
    bt5 = types.InlineKeyboardButton('✍️Подать анкету', callback_data='5')
    markup.row(bt4, bt5)
    bot.send_message(message.chat.id,f'👋🏻 Добро пожаловать, {message.from_user.first_name}! \n\nНаш элитный сервис эскорт-услуг предоставляет вам доступ к тщательно отобранным спутницам высшего класса для любых ваших потребностей. \n\nМы гарантируем полную конфиденциальность, безупречный сервис и удовлетворение любых ваших пожеланий.', reply_markup=markup)

@bot.callback_query_handler(func=lambda callback: True)
def callback_mes(callback):
    if callback.data == '1':
        markup = types.InlineKeyboardMarkup()
        bt6 = types.InlineKeyboardButton('🔙Назад', callback_data='6')
        markup.row(bt6)
        bot.send_message(callback.message.chat.id, '🧑 Ваш профиль\nСтатус аккаунта: Активен\n\n🕓Количество купленных часов: 0\n👩Количество приобретенных моделей: 0\n💰Общая сумма всех покупок: 0 ₽\n💎Статус: FREE\n🎫Персональная скидка: none', reply_markup=markup)

    elif callback.data == '6':
        markup = types.InlineKeyboardMarkup()
        bt1 = types.InlineKeyboardButton('👤Профиль', callback_data='1')
        bt2 = types.InlineKeyboardButton('💝‍Модели', callback_data='2')
        markup.row(bt1, bt2)
        bt3 = types.InlineKeyboardButton('ℹ️Информация', callback_data='3')
        markup.row(bt3)
        bt4 = types.InlineKeyboardButton('💬Поддержка', callback_data='4')
        bt5 = types.InlineKeyboardButton('✍️Подать анкету', callback_data='5')
        markup.row(bt4, bt5)
        bot.send_message(callback.message.chat.id,f'👋🏻 Добро пожаловать, {callback.message.from_user.first_name}! \n\nНаш элитный сервис эскорт-услуг предоставляет вам доступ к тщательно отобранным спутницам высшего класса для любых ваших потребностей. \n\nМы гарантируем полную конфиденциальность, безупречный сервис и удовлетворение любых ваших пожеланий.',reply_markup=markup)

    elif callback.data == '4':
        markup = types.InlineKeyboardMarkup()
        bt6 = types.InlineKeyboardButton('🔙Назад', callback_data='6')
        markup.row(bt6)
        bot.send_message(callback.message.chat.id, '💬 Поддержка\n\nЕсли у вас возникли вопросы или проблемы, обратитесь к нашей службе поддержки:\n\n💬 Telegram: @verschina_manager\n⏰ Время работы: 9:00 - 23:00 (МСК)\n\nМы ответим в течение 24 часов!', reply_markup=markup)

    elif callback.data == '2':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        bt12 = types.InlineKeyboardButton('🗂Каталог', callback_data='11')
        bt13 = types.InlineKeyboardButton('💵Оплатить', callback_data='12')
        markup.row(bt11, bt12, bt13)
        bot.send_message(callback.message.chat.id, '💝‍ Модели\n\nНаше агентство предоставляет полный спектр моделей и услуг премиум-класса. \n\nВ каталоге представлены: модели славянской, азиатской, европейской и экзотической внешности; возрастной диапазон 18-35 лет. Готовые выполнить с удовольствием любые ваши пожелания и прихоти. \n\nВсе модели проходят медицинский контроль, профессиональную подготовку и обучение технике безопасности. Доступны модели различной ценовой категории - от стандарт до VIP-уровня.', reply_markup=markup)
    elif callback.data == '12':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        bt12 = types.InlineKeyboardButton('💲Оплата', callback_data='111')
        markup.row(bt11, bt12)
        bot.send_message(callback.message.chat.id, '💵 Оплатить \n\nДорогой пользователь. \nДля оплаты модели в нашем боте вам потребуется:\n\n- Выбрать модель в разделе  "🗂 Каталог"\n- Произвести оплату с помощью криптовалюты, найти инструкцию по оплате ею можно в разделе  "💲 Оплата"\n- Переслать анкету модели и скриншот оплаты нашему менеджеру @verschina_manager\n- Согласовать место и время с нашим менеджером\n\nУдачи в новых ощущениях с нашими красавицами!', reply_markup=markup)

    elif callback.data == '11':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        markup.row(bt11)
        bot.send_message(callback.message.chat.id, '🗂 Каталог\n\nДля вашего удобства мы создали частный телеграмм канал\nдля более комфортного ознакомления с нашими моделями.\nПерейти в него вы можете по следующей ссылке:\n\nhttps://t.me/+-ImECR2D4sI5NDYy\n\nС уважением,\nКоманда технической поддержки вашего эскорт агентства.', reply_markup=markup)

    elif callback.data == '10':
        markup = types.InlineKeyboardMarkup()
        bt1 = types.InlineKeyboardButton('👤Профиль', callback_data='1')
        bt2 = types.InlineKeyboardButton('💝‍Модели', callback_data='2')
        markup.row(bt1, bt2)
        bt3 = types.InlineKeyboardButton('ℹ️Информация', callback_data='3')
        markup.row(bt3)
        bt4 = types.InlineKeyboardButton('💬Поддержка', callback_data='4')
        bt5 = types.InlineKeyboardButton('✍️Подать анкету', callback_data='5')
        markup.row(bt4, bt5)
        bot.send_message(callback.message.chat.id,f'👋🏻 Добро пожаловать, {callback.message.from_user.first_name}! \n\nНаш элитный сервис эскорт-услуг предоставляет вам доступ к тщательно отобранным спутницам высшего класса для любых ваших потребностей. С\nМы гарантируем полную конфиденциальность, безупречный сервис и удовлетворение любых ваших пожеланий.',reply_markup=markup)

    elif callback.data == '5':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        bt55 = types.InlineKeyboardButton('✍️Подать анкету', callback_data='55')
        markup.row(bt11, bt55)
        bot.send_message(callback.message.chat.id, f'Добро пожаловать!\n\nБлагодарим за интерес к нашему каталогу анкет. Мы рады, что Вы хотите присоединиться к нашей команде.\n\nВнимание! Перед подачей анкеты ознакомьтесь с условиями:\n\nВозраст и пол:\n- Анкеты принимаются только от девушек от 18 до 35 лет.\n\nВерификация:\n- Для размещения анкеты необходимо подтвердить личность через техническую поддержку. Это гарантирует безопасность и достоверность данных.\n\nПубликация анкеты:\n- Анкета размещается только после успешной верификации.\n- Сервис оставляет за собой право отказать в публикации при несоответствии требованиям или некорректных данных.\n- При необходимости может быть запрошена дополнительная информация или документы.', reply_markup=markup)

    elif callback.data == '55':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        markup.row(bt11)
        bot.send_message(callback.message.chat.id, 'Личные данные:\n- Имя: \n- Дата рождения: \n\nПараметры:\n- Рост: \n- Вес: \n- Возраст: \n- Размер груди: \n\nФотографии:\nПожалуйста, загрузите следующие фотографии\n- Портретное фото:\n- Фото в полный рост:\n- Дополнительные фото: (необязательно)\n\nДополнительная информация:\n- Опыт работы в модельной индустрии: \n- Примечания:\n\nПришлите заполненную анкету нашему менеджеру @verschina_manager', reply_markup=markup)

    elif callback.data == '3':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        bt12 = types.InlineKeyboardButton('💲Оплата', callback_data='111')
        markup.row(bt11, bt12)
        bot.send_message(callback.message.chat.id, f'ℹ️ Информация\n\nДорогие пользователи.\n\nХотелось бы поделиться информацией о нашем проекте, который разработан для обеспечения быстрого и комфортного поиска. Теперь вам больше не потребуется затрачивать значительное количество времени и усилий на поиск идеального способа провести досуг.\n\nМы создали структуру нашего сервиса с учетом удобства для каждого пользователя. Это позволяет сделать выбор быстрее и более простым, убирая лишние сложности.\n\nПочему бы вам не избежать дополнительных трудностей в поисках удовольствия?\n\nОсобое внимание следует уделить тому, что мы придерживаемся политики полной анонимности для наших клиентов, мы не требуем предоставления персональных данных и вся оплата происходит через криптовалюту.\n\nОбновления ваших статусов в разделе "👤Профиль" происходят в течение 45 минут.\n\nВ разделе "💲Оплата" есть вся информация по поводу перевода с карты на крипто кошелёк.\n\n🎫Персональная скидка\n\nДля новых покупателей действует акция: при покупке от 2 часов, 1 час бесплатно.\n\nДля всех остальных:\nпри суммарной покупке от 20 часов, скидка 5%\nпри суммарной покупке от 50 часов, скидка 10%\nпри суммарной покупке от 100 часов, скидка 15%\n\n💎Cтатус\n\nFREE - для получения этого статуса, требуется быть участником бота (Доступно: бронь моделей до 1 часа, встреча с моделью в течение 1 часа)\n\nBRONZE - для получения этого статуса, сумма всех ваших покупок должна быть не менее 7.000 рублей (Доступно: бронь моделей ускорена до 50 минут, встреча с моделью в течение 1 часа)\n\nGOLD - для получения этого статуса, сумма всех ваших покупок должна быть не менее 15.000 рублей (Доступно: бронь моделей ускорена до 40 минут, встреча с моделью в течение 1 часа)\n\nTITAN - для получения этого статуса, сумма всех ваших покупок должна быть не менее 25.000 рублей (Доступно: бронь моделей ускорена до 30 минут, встреча с моделью в течение 1 часа)\n\nDIAMOND - для получения этого статуса, сумма всех ваших покупок должна быть не менее 30.000 рублей (Доступно: бронь моделей ускорена до 20 минут, встреча с моделью в течение 45 минут)\n\nEXCLUSIVE - для получения этого статуса, сумма всех ваших покупок должна быть не менее 50.000 рублей (Доступно: бронь моделей мгновенная, встреча с моделью в течение 30 минут)\n\nС уважением,\nКоманда технической поддержки вашего эскорт агентства.',reply_markup=markup)

    elif callback.data == '111':
        markup = types.InlineKeyboardMarkup()
        bt11 = types.InlineKeyboardButton('🔙Назад', callback_data='10')
        markup.row(bt11)
        bot.send_message(callback.message.chat.id, f'💲 Оплата\n\nДорогие, пользователи.\n\nВсе платежные операции происходят через криптовалюту для полной анонимности.\nПеревести ее можно с помощью вашего банковского приложения. Это все очень легко и делается за пару минут.Для вашего удобства наша команда создала подробную инструкция для перевода.\n\nДля начала зайдите на любой крипто обменник, например Bestchange, вот ссылка для вашего удобства:\n\nhttps://www.bestchange.net/', reply_markup=markup)

        f1 = open('b1.jpg', 'rb')
        f2 = open('b2.jpg', 'rb')
        f3 = open('b3.jpg', 'rb')
        f4 = open('b4.jpg', 'rb')
        f5 = open('b5.jpg', 'rb')
        f6 = open('b6.jpg', 'rb')
        f7 = open('b7.jpg', 'rb')

        bot.send_photo(callback.message.chat.id, f1)
        bot.send_message(callback.message.chat.id, 'Для начала выберите удобный для вас банк, например SberBank:')
        bot.send_photo(callback.message.chat.id, f5)
        bot.send_message(callback.message.chat.id, 'После выберите криптовалюту Tether TRC20 USDT, если вы выберите что-то иное, то платеж потеряется:')
        bot.send_photo(callback.message.chat.id, f4)
        bot.send_message(callback.message.chat.id, 'Примерно так должен выглядеть ваш выбор:')
        bot.send_photo(callback.message.chat.id, f3)
        bot.send_message(callback.message.chat.id, 'После, в списке обменников выберите любой удобный на ваш взгляд обменник, например "Метка", отличный обменник с приемлемым курсом и большим количеством отзывов (15.000+):')
        bot.send_photo(callback.message.chat.id, f2)
        bot.send_message(callback.message.chat.id, 'Нажмите на этот обменник для перехода на его сайт, после введите нужную сумму, обменник сам посчитает нужное количество криптовалюты, после нажмите на кнопку "Далее":')
        bot.send_photo(callback.message.chat.id, f6)
        bot.send_message(callback.message.chat.id, 'Далее, введите нужные данные для перевода и в строке "Кошелёк Tether (TRC20)" вставьте номер нашего крипто кошелька TDnuW1MyGqRocQzXkyxbFymvsEijMo9RRS')
        bot.send_photo(callback.message.chat.id, f7)
        bot.send_message(callback.message.chat.id, 'Произведите оплату и пришлите скриншот перевода из вашего банковского приложения или же с самого сайта обменника нашему менеджеру.\n\nС уважением,\nКоманда технической поддержки вашего эскорт агентства.', reply_markup=markup)

bot.polling(non_stop=True)