languages = {
    "Ukrainian": "ukr",
    "English": "en"
}

def settings_uk(camera_id, name, password, is_working, user_id):
    return f'*Налаштування камери 📷*\n\n 🤫 Айді - {camera_id}\n 🫵 Ім\'я - {name}\n 🤐 Пароль - {password}\n 🖋️ Чи працює - {"так" if is_working else "ні"}\n 🥸 Власник - {user_id}\n\n *Оберіть* дію, яку б хотіли *виконати* по відношеню до цієї *камери* 🫳:'

messages = {
    "ukr": {
        "start": "*Вітаю* 😀\nЯ бот 🤖, *створенний* для кооперації з вашою *камерою* 📷 для захисту *оселі*. \n\n*Мої задачі* ✅:\n 🛠️ Надати вам зручні *інструменти* для будь-якого *маніпулювання* станом вашрї камери,\n ⚠️ *Оповіщати* вас про *вторгнення* в поле зору камери,\n 📺 Надсилати вам відео-звіт з камери,\n 🔭 Дати вам можливість переглядати старі відео з камери.\n\nСподіваюсь, ми *спрацюємось* 🙃!\n _У випадку виникнення будь-яких негараздів з роботою бота/камери, використайте команду /support для їх вирішення 🫂._",
        "language": "Для *покращення* користувацького *досвіду*, рекомендую обрати *мову* моїх відповідей 💬.",
        "returning": "*Ура* 🥳\nВи *повернулись*! Тепер ви знову зможете *використовувати* функціонал вашої *камери* на *повну* 📷.",
        "choice": "Тепер ви можете *під'єднатись* 🔌 до вже зареєстрованної і *працюючої* камери, або ж *зареєструвати* ⌨️ свою нову *камеру* 📲.",
        "main_markup": "Головне меню 💡\n_Для подальшого виклику, використовуйте команду /menu_",
        "language_markup": "Оберіть мову 🗣️",
        "choice_markup": "*Зареєструйте* нову *камеру* 📷 або *підключіться* до вже працюючої 🔨",
        "language_success": "*Ура* 👏!\nВи успішно *встановили* свою мову! Сподіваємось, надалі, вам так буде *зручніше* 🙃",
        "add_id": "Ви *успішно* почати процес *реєстрації* вашої *камери* 📷. \nЗнизу на її основі написаний *айді*, будь-ласка, надайте його ⌨️:",
        "add_find_error": "*Помилка 🚨!*\nКамери з цим айді *не існує* або вона вже *зареєстрована* 😟...\n_Будь ласка, перевірте айді камери ще раз 📃._",
        "add_password": "*Чудово 😄!*\nКамера з вашим айді *знайдена* і ще *не зареєстрована*. Для завершення реєстрації, будь-ласка, *напишіт*ь пароль для камери ⌨️:",
        "invalid_password": "*О, ні 😟...*\n Ваш *пароль* занадто *довгий*, напишіть пароль до *50-ти* символів 🪷.",
        "add_success": "*Ураа 👏!*\nВи успішно *зареєстрували* камеру! Тепер ви, будучи її *власником*, можете нею *керувати*, *дивитись* записані нею відео та *отримувати* сповіщення про активацію 📌.",
        "invalid_id": "*О, ні 😟...*\nВи вписали *невалідний* айді. Він має *складатись* лише з *цифр* 🔢!",
        "join_id": "Ви *успішно* почати процес *під'єднання* до *камери* 📷. \nБудь-ласка, *введіть* її *айді* ⌨️:",
        "join_find_error": "*Помилка 🚨!*\nКамери з цим айді *не існує* або вона ще *не зареєстрована* 😟...\n_Будь ласка, перевірте айді камери ще раз 📃._",
        "join_password": "*Чудово 😄!*\nКамера з вашим айді *знайдена* і вже *зареєстрована*. Для завершення реєстрації, будь-ласка, *напишіть* пароль від камери ⌨️:",
        "join_fail": "*Шкода 😢...*\nСхоже, ви вписали *не правильний* пароль від камери... Будь-ласка, *перевірте* його ще раз ☝️.",
        "join_success": "*Ура 😁!*\nВи *успішно* приєднались до камери! Тепер ви можете *дізнаватись* її *стан* (ввімкнена/вимкнена), *отримувати* сповіщення про *активацію*, *дивитись* записані з неї *відео* 🔭.",
        "language_message": "Будь-ласка, *оберіть* мову моїх *відповідей* в меню *вище* 🔝",
        "choice_message": "Будь-ласка, *оберіть* дію *вище* 🔝",
        "manipulations": "*Оберіть* камеру для подальших *маніпуляцій* з нею 🛠️\n_Тут розміщені лише камери, власником яких ви є 🧰._",
        "settings": settings_uk,
        "camera_not_in_state": "*Гей 🗣️!*\nНа цьому *етапі* ви *не можете* змінювати *стан* камери 🛠️! Щоб *зробити* це *правильно*, *перейдіть* по ланцюжку *налаштувань* ⛓️.",
        "cameras_start": "Ура 🥳!\nВи успішно *ввімкнули* камеру 📸!",
        "cameras_stop": "Ура 🧒!\nВи успішно *вимкнули* камеру 📷!",
        "change_cameras_name": "*Напишіть* нове, бажане вами *ім'я* для камери 😇:",
        "change_cameras_password": "*Напишіть* новий, бажаний вами *пароль* для камери 🤫:",
        "change_cameras_name_success": "*Чудово 😉!*\nВи успішно *змінили* *ім'я* вашої *камери* 😘.",
        "change_cameras_password_success": "*Добре 😊!*\nВи успішно *змінили* *пароль* вашої *камери* 😁.",
        "invalid_cameras_param": "*О, ні 😥...*\nВи *ввели* занадто *довгий* текст. *Максимально допустима* кількість символів - *50*.",
        "successful_delete": "*Вийшло 😊!*\nВи успішно *видалили* вашу *камеру* 📷.\n_Тепер її можна перезареєструвати 📝._",

    },
    "en": { #NOT FINISHED ----------------------
        "start": "*Hello* 😀\nI'm a bot 🤖 *created* to work with your *camera* 📷 to protect your *home*. \n\n*My tasks* ✅:\n 🛠️ Give you convenient *tools* for any *control* of your camera's state,\n ⚠️ *Alert* you to *intrusions* in the camera's field of view,\n 📺 Send you video reports from the camera,\n 🔭 Let you browse older videos from the camera.\n\nI hope we'll *make a great team* 🙃!\n _If any issues come up with the bot or camera, use the /support command to resolve them 🫂._",
        "language": "To *improve* your user *experience*, I recommend choosing the *language* for my replies 💬.",
        "returning": "*Hooray* 🥳\nYou're *back*! Now you can *use* your *camera's* features to the *fullest* again 📷.",
        "choice": "Now you can *connect* 🔌 to an already registered and *working* camera, or *register* ⌨️ your new *camera* 📲.",
        "main_markup": "Main menu 💡\n_To open it later, use the /menu command_",
        "language_markup": "Choose a language 🗣️",
        "choice_markup": "*Register* a new *camera* 📷 or *connect* to a working one 🔨",
        "language_success": "*Hooray* 👏!\nYou've successfully *set* your language! We hope this makes things *more convenient* for you going forward 🙃"
    },
}

markups = {
    "ukr": {
        "languages": {
            "Ukrainian": "Українська 🇺🇦",
            "English": "Англійська 🇺🇸"
        },
        "choice": {
            "Add": "Зареєструвати нову камеру ➕",
            "Join": "Приєднатись до камери 🔌"
        },
        "main": {
            "Videos": "Відео з камер 📺",
            "Manipulations": "Маніпуляції з камерами 📷",
            "Support": "Підтримка 🫂",
            "Add": "Зареєструвати нову камеру ➕",
            "Join": "Приєднатись до камери 🔌"
        },
        "manipulations": {
            "menu": "Меню"
        },
        "settings": {
            "start": "Старт",
            "stop": "Стоп",
            "change_name": "Змінити ім'я",
            "change_password": "Змінити пароль",
            "videos": "Відео",
            "delete": "Видалити",
            "menu": "Меню",
        },
    },
    "en": {
        "languages": {
            "Ukrainian": "Ukrainian 🇺🇦",
            "English": "English 🇺🇸",
        },
        "choice": {
            "Add": "Register a new camera ➕",
            "Join": "Join a camera 🔌"
        },
        "main": {
            "Videos": "Camera videos 📺",
            "Manipulations": "Camera controls 📷",
            "Support": "Support 🫂"
        }
    },
}