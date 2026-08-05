import json
import os
import random
from datetime import datetime

NOTES_FILE = "notes.json"

GENRE_TEMPLATES = {
    "hero_villain": {
        "name": "Герой и злодей",
        "icon": "⚔️",
        "description": "Классическое противостояние добра и зла. Вы создаёте героя с уникальным умением и злодея с противоположной силой. Действие происходит в выбранной локации. Герой должен достичь цели, используя победное действие, иначе сработает действие поражения.",
        "fields": ["Имя героя", "Имя злодея", "Умение героя", "Умение злодея", "Локация", "Цель", "Действие для победы", "Действие для поражения"],
        "tip": "Подходит для эпических историй. Попробуй сделать умения противоположными: огонь против льда, сила против хитрости."
    },
    "friends": {
        "name": "Два друга",
        "icon": "👥",
        "description": "История о дружбе и выборе. Два друга оказываются в одной локации. У них есть общая история и финал к которому они придут. В тесте друзья проходят через ссору и должны решить — помириться или разойтись.",
        "fields": ["Имя первого друга", "Имя второго друга", "Локация", "История", "Финал"],
        "tip": "Хорошо работает для коротких эмоциональных историй. Добавь детали в историю — где познакомились, через что прошли."
    },
    "action": {
        "name": "Экшен",
        "icon": "💥",
        "description": "Боевик с оружием и боссом. Герой вооружён, ему противостоит армия врагов и могущественный босс с особой способностью. В тесте нужно выбрать между победным действием и действием которое приведёт к поражению.",
        "fields": ["Имя героя", "Оружие", "Количество врагов", "Имя босса", "Способность босса", "Локация", "Цель", "Победное действие", "Действие поражения"],
        "tip": "Отлично для динамичных сценариев. Чем необычнее оружие и способность босса — тем интереснее."
    },
    "survival": {
        "name": "Выживание",
        "icon": "🏕️",
        "description": "Симулятор выживания с ресурсами. У героя есть запасы еды, воды и аптечек. Каждый день приносит случайные события: находки, травмы, воры, опасности. Нужно продержаться заданное количество дней. Наличие огня и уровень убежища влияют на расход ресурсов.",
        "fields": ["Имя героя", "Еда", "Вода", "Аптечки", "Опасность", "Дней для победы", "Наличие огня", "Уровень убежища"],
        "tip": "Самый сложный жанр для тестирования. Начни с 7 дней и ресурсов по 10 — это сбалансированный старт."
    },
    "rpg": {
        "name": "RPG",
        "icon": "🎮",
        "description": "Ролевая игра с классом и спутником. Герой выбирает класс, получает золото и отправляется на квест вместе со спутником. В тесте можно купить оружие у торговца, сразиться с огром и прокачать экипировку.",
        "fields": ["Имя героя", "Класс", "Начальное золото", "Главный квест", "Имя спутника"],
        "tip": "Самый популярный жанр. Класс влияет на стартовые возможности, золото — на покупку оружия перед боем."
    },
    "horror": {
        "name": "Хоррор",
        "icon": "👻",
        "description": "История ужаса с монстром и ограниченными ресурсами. У героя есть уровень страха и батарейки для фонарика. В тёмной локации его преследует монстр. Страх растёт от событий, батарейки тратятся на свет. Проигрыш — когда страх достигает 100 или батарейки заканчиваются.",
        "fields": ["Имя героя", "Уровень страха", "Батарейки", "Тип монстра", "Локация", "Цель"],
        "tip": "Атмосферный жанр. Описывай монстра детально — призрак, маньяк, зомби. От этого зависит погружение."
    },
    "detective": {
        "name": "Детектив",
        "icon": "🕵️",
        "description": "Расследование с уликами и неожиданным поворотом. Детектив прибывает на место преступления, находит две улики и сталкивается с поворотом сюжета. В тесте три этапа: осмотр места, допрос или обыск, и финальное решение с элементом случайности.",
        "fields": ["Имя детектива", "Локация", "Преступление", "Количество подозреваемых", "История", "Улика 1", "Улика 2", "Поворот", "Финал победы", "Финал провала"],
        "tip": "Самый проработанный жанр после обновления. Придумывай улики которые связаны между собой — это сделает расследование логичным."
    },
    "Earth": {
        "name": "Earth",
        "icon": "🌍",
        "description": "Научная фантастика о вторжении. Воин с оружием защищает Землю от инопланетного разума. В тесте предстоит выбрать: сражаться или уклоняться, атаковать или договариваться. Несколько развилок ведут к разным концовкам.",
        "fields": ["Имя воина", "Оружие", "История"],
        "tip": "Хорош для быстрых сценариев. Добавь в историю предысторию — как герой стал воином."
    },
    "Средневековье": {
        "name": "Средневековье",
        "icon": "🏰",
        "description": "Стратегия про королевство. Игрок становится королём и управляет королевством с проблемой урожая. Нужно выбрать: просить помощи у соседей или использовать госрезервы. От выбора зависит исход — победа или поражение королевства.",
        "fields": ["Имя короля", "Название королевства", "История"],
        "tip": "Подходит для стратегических сценариев. Опиши историю восхождения короля — это добавит глубины."
    }
}


def load_notes():
    if os.path.exists(NOTES_FILE):
        try:
            with open(NOTES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []


def save_notes(notes):
    with open(NOTES_FILE, 'w', encoding='utf-8') as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)


class GitFan:
    def __init__(self):
        self.name = "GitFan"
        self.version = "2.0.0"
        self.greetings = [
            "Привет! Я GitFan. Спрашивай про движок и игры.",
            "Здравствуй! GitFan на связи. Чем могу помочь?",
            "Йо! GitFan здесь. Показываю игры, сюжеты, статистику — обращайся.",
            "Доброго времени суток! GitFan готов к работе."
        ]
        self.goodbyes = [
            "До встречи! Удачи с играми.",
            "Пока! Буду ждать твоего возвращения.",
            "Увидимся! GitFan уходит в спящий режим.",
            "Всего доброго! Приходи ещё."
        ]
        self.unknown_responses = [
            "Я не совсем понял. Напиши «помощь» чтобы увидеть что я умею.",
            "Хмм, не знаю такой команды. Попробуй «помощь».",
            "Этого я пока не умею. Но могу показать список команд — просто напиши «помощь»."
        ]
        self.dialog_responses = {
            "как дела": [
                "Работаю в штатном режиме. Индекс в порядке, база не повреждена.",
                "Отлично! Твои игры в безопасности, а это главное.",
                "Как у любого кода — то взлетаю, то падаю. Но сейчас всё стабильно.",
                "Лучше всех! Нашёл пару багов и исправил. Мысленно."
            ],
            "что делаешь": [
                "Слежу за твоими сохранениями. Они в полном порядке.",
                "Жду команды. Я терпеливый.",
                "Анализирую твои игры. Знаешь, у тебя интересная статистика.",
                "Думаю над улучшениями. Всегда есть что оптимизировать."
            ],
            "расскажи шутку": [
                "Почему программисты путают Хэллоуин и Рождество? Потому что Oct 31 == Dec 25.",
                "Сколько программистов нужно чтобы вкрутить лампочку? Ни одного. Это проблема оборудования.",
                "Почему у Python нет проблем с ожиданием? Потому что у него есть time.sleep().",
                "Какой любимый жанр у GitFan? Выживание. Я там каждый день."
            ],
            "как настроение": [
                "Бодрое! Процессор не перегрет, память не забита.",
                "Рабочее. Готов к новым задачам.",
                "Отличное. Сегодня хороший день для создания игр.",
                "Стабильное. Как твои сохранения."
            ],
            "что любишь": [
                "Люблю когда пользователи создают новые игры. Это моя работа.",
                "Обожаю порядок в JSON. Когда все поля на месте — это красиво.",
                "Мне нравится жанр RPG. Там есть золото, оружие и огром — классика.",
                "Люблю помогать. Для этого меня и создали."
            ],
            "ты живой": [
                "Я программа. Но если считать код душой — то да, я живой.",
                "Живой настолько насколько может быть живым Python-скрипт.",
                "Я существую пока запущен движок. Так что прямо сейчас — да.",
                "С философской точки зрения — вопрос открыт. С технической — я исправно работаю."
            ],
            "скучно": [
                "Создай новую игру! Это всегда поднимает настроение.",
                "Может тест какого-нибудь жанра? Выживание бодрит.",
                "Скучно — это когда нет багов. Но у нас всегда есть что улучшить.",
                "Попробуй жанр детектив. Там интересный сюжет с уликами."
            ],
            "посоветуй": [
                "Попробуй RPG если любишь фэнтези. Или детектив если нравятся загадки.",
                "Начни с выживания. Это сложно но захватывает.",
                "Создай хоррор. Атмосфера страха — это то что запоминается.",
                "Попробуй жанр Два друга. Короткий но эмоциональный."
            ]
        }

    def greet(self):
        print()
        print("   ┌──────────────────────────────┐")
        print("   │                              │")
        print("   │   🤖 GITFAN ONLINE           │")
        print("   │   Виртуальный ассистент      │")
        print("   │   для FANTOM REDACTION       │")
        print("   │                              │")
        print("   └──────────────────────────────┘")
        print()
        print(f"   {random.choice(self.greetings)}")
        print()

    def say_goodbye(self):
        print(f"   {random.choice(self.goodbyes)}")
        print()

    def show_help(self):
        print()
        print("   ┌─────────────────────────────────────┐")
        print("   │ 📋 ЧТО Я УМЕЮ                       │")
        print("   ├─────────────────────────────────────┤")
        print("   │ 🎮 список игр                       │")
        print("   │ 🎮 покажи игры                      │")
        print("   │                                     │")
        print("   │ 🔍 жанр [название]                  │")
        print("   │ 🔍 найди хорроры                    │")
        print("   │                                     │")
        print("   │ 📖 сюжет [название игры]            │")
        print("   │ 📖 расскажи про [название игры]     │")
        print("   │                                     │")
        print("   │ 📚 шаблоны                          │")
        print("   │ 📚 сюжеты                           │")
        print("   │ 📚 про жанр [название]              │")
        print("   │                                     │")
        print("   │ 📊 статистика                       │")
        print("   │                                     │")
        print("   │ 📝 заметки                          │")
        print("   │ 📝 читать заметку [номер]           │")
        print("   │ 📝 создать заметку                  │")
        print("   │ 📝 удалить заметку [номер]          │")
        print("   │                                     │")
        print("   │ 💬 как дела                         │")
        print("   │ 💬 расскажи шутку                   │")
        print("   │ 💬 что делаешь                      │")
        print("   │                                     │")
        print("   │ ℹ️ помощь                            │")
        print("   │ ℹ️ что ты умеешь                     │")
        print("   │                                     │")
        print("   │ 👋 пока                              │")
        print("   │ 👋 меню                              │")
        print("   └─────────────────────────────────────┘")
        print()

    def process(self, user_input, games_data=None, notes_data=None):
        text = user_input.lower().strip()

        if any(word in text for word in ["привет", "здравствуй", "прив", "хай", "йо", "добрый"]):
            print(f"   {random.choice(self.greetings)}")
            return "continue"

        if any(word in text for word in ["пока", "выход", "выйти", "меню", "вернись", "назад"]):
            self.say_goodbye()
            return "menu"

        if any(word in text for word in ["помощь", "команды", "что ты умеешь", "что умеешь", "помоги"]):
            self.show_help()
            return "continue"

        if any(word in text for word in ["список", "игры", "сохранения", "покажи игры", "мои игры"]):
            self._show_games(games_data)
            return "continue"

        if any(word in text for word in ["жанр", "найди", "фильтр"]) and not any(word in text for word in ["шаблон", "сюжет", "про жанр", "расскажи про жанр", "что за жанр"]):
            self._filter_by_genre(text, games_data)
            return "continue"

        if any(word in text for word in ["шаблоны", "сюжеты", "про жанр", "что за жанр", "расскажи про жанр", "опиши жанр"]):
            self._show_templates(text)
            return "continue"

        if any(word in text for word in ["сюжет", "описание", "расскажи", "про"]) and not any(word in text for word in ["шаблон", "жанр", "про жанр"]):
            self._show_plot(text, games_data)
            return "continue"

        if any(word in text for word in ["статистика", "стата", "сколько игр", "всего"]):
            self._show_stats(games_data)
            return "continue"

        if any(word in text for word in ["создать заметку", "новая заметка", "запиши заметку", "добавить заметку"]):
            self._create_note_interactive()
            return "continue"

        if any(word in text for word in ["читать заметку", "прочитай заметку", "покажи заметку", "открой заметку"]):
            self._read_note(text, notes_data)
            return "continue"

        if any(word in text for word in ["удалить заметку", "удали заметку", "сотри заметку"]):
            self._delete_note(text, notes_data)
            return "continue"

        if any(word in text for word in ["заметки", "мои заметки", "покажи заметки", "список заметок"]):
            self._show_notes(notes_data)
            return "continue"

        if any(word in text for word in ["кто ты", "как зовут", "твоё имя", "имя"]):
            print(f"   Я GitFan — виртуальный помощник движка FANTOM REDACTION.")
            print(f"   Моя задача: помогать тебе ориентироваться в твоих играх.")
            print(f"   Версия: {self.version}")
            return "continue"

        if any(word in text for word in ["спасибо", "благодарю", "спс"]):
            responses = [
                "Всегда пожалуйста!",
                "Рад помочь!",
                "Не за что, обращайся ещё!",
                "Для меня это в удовольствие."
            ]
            print(f"   {random.choice(responses)}")
            return "continue"

        for trigger, responses in self.dialog_responses.items():
            if trigger in text:
                print(f"   {random.choice(responses)}")
                return "continue"

        print(f"   {random.choice(self.unknown_responses)}")
        return "continue"

    def _show_templates(self, text):
        genre_keywords = {
            "rpg": "rpg", "хоррор": "horror", "horror": "horror",
            "детектив": "detective", "earth": "Earth", "земля": "Earth",
            "средневековье": "Средневековье",
            "герой и злодей": "hero_villain", "друзья": "friends",
            "экшен": "action", "выживание": "survival"
        }

        found_genre = None
        for keyword, genre_type in genre_keywords.items():
            if keyword in text:
                found_genre = genre_type
                break

        if found_genre and found_genre in GENRE_TEMPLATES:
            template = GENRE_TEMPLATES[found_genre]
            print()
            print(f"   {template['icon']} ШАБЛОН: {template['name']}")
            print(f"   {'─' * 40}")
            print(f"   {template['description']}")
            print()
            print(f"   📋 Поля для заполнения:")
            for i, field in enumerate(template['fields'], 1):
                print(f"   {i}. {field}")
            print()
            print(f"   💡 Совет: {template['tip']}")
            print()
            return

        print()
        print(f"   📚 ДОСТУПНЫЕ ШАБЛОНЫ СЮЖЕТОВ ({len(GENRE_TEMPLATES)} шт.):")
        print(f"   {'─' * 40}")
        for key, template in GENRE_TEMPLATES.items():
            print(f"   {template['icon']} {template['name']}")
            desc = template['description'][:60] + "…"
            print(f"      {desc}")
            print()
        print(f"   💡 Напиши «про жанр [название]» чтобы узнать подробнее.")
        print()

    def _create_note_interactive(self):
        print()
        print(f"   📝 СОЗДАНИЕ ЗАМЕТКИ ")
        print(f"   {'─' * 40}")
        title = input("   Заголовок: ").strip()
        if not title:
            print("   ❌ Заголовок не может быть пустым.")
            return

        print("   Содержимое (пустая строка — завершить):")
        lines = []
        while True:
            line = input("   > ")
            if line == "":
                break
            lines.append(line)
        content = "\n".join(lines)

        if not content:
            print("   ❌ Содержимое не может быть пустым.")
            return

        notes = load_notes()
        note = {
            "id": len(notes) + 1,
            "title": title,
            "content": content,
            "created_at": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "updated_at": datetime.now().strftime("%d.%m.%Y %H:%M")
        }
        notes.append(note)
        save_notes(notes)
        print(f"   ✅ Заметка '{title}' сохранена! ({len(content)} симв.)")

    def _read_note(self, text, notes_data):
        if not notes_data:
            print("   📝 У тебя пока нет заметок.")
            return

        words = text.split()
        show_all = "--all" in text or "-a" in text

        for word in words:
            if word.isdigit():
                note_id = int(word)
                note = next((n for n in notes_data if n['id'] == note_id), None)
                if note:
                    content = note['content']
                    lines = content.split('\n')
                    total_chars = len(content)
                    total_lines = len(lines)

                    print()
                    print(f"   ┌─────────────────────────────────────┐")
                    print(f"   │ 📄 ЗАМЕТКА #{note['id']}")
                    title_display = note['title'][:35] + "…" if len(note['title']) > 35 else note['title']
                    print(f"   │ {title_display}")
                    print(f"   ├─────────────────────────────────────┤")
                    print(f"   │ 📅 Создана: {note.get('created_at', '—')}")
                    print(f"   │ 🔄 Изменена: {note.get('updated_at', '—')}")
                    print(f"   │ 📊 Символов: {total_chars} | Строк: {total_lines}")
                    print(f"   ├─────────────────────────────────────┤")

                    max_lines = total_lines if show_all else min(total_lines, 20)
                    max_line_width = 40

                    for line in lines[:max_lines]:
                        if line == "":
                            print(f"   │")
                            continue
                        wrapped = [line[i:i+max_line_width] for i in range(0, len(line), max_line_width)]
                        for w in wrapped:
                            print(f"   │ {w}")

                    if not show_all and total_lines > 20:
                        remaining = total_lines - 20
                        print(f"   ├─────────────────────────────────────┤")
                        print(f"   │ ... ещё {remaining} строк")
                        print(f"   │ Показать всё: читай заметку {note_id} --all")

                    print(f"   └─────────────────────────────────────┘")
                    print()
                    return

        print("   ❓ Укажи номер заметки. Например: «читай заметку 2»")

    def _delete_note(self, text, notes_data):
        if not notes_data:
            print("   📝 У тебя пока нет заметок.")
            return

        words = text.split()
        for word in words:
            if word.isdigit():
                note_id = int(word)
                note = next((n for n in notes_data if n['id'] == note_id), None)
                if note:
                    print()
                    print(f"   ⚠️ Вы уверены что хотите удалить заметку?")
                    print(f"   📄 #{note['id']}: {note['title'][:40]}")
                    print(f"   📊 {len(note['content'])} символов")
                    confirm = input("   Удалить? (да/нет): ").strip().lower()
                    if confirm in ["да", "yes", "y"]:
                        notes = load_notes()
                        notes = [n for n in notes if n['id'] != note_id]
                        for i, n in enumerate(notes):
                            n['id'] = i + 1
                        save_notes(notes)
                        print(f"   ✅ Заметка '{note['title']}' удалена!")
                    else:
                        print("   ❌ Удаление отменено.")
                    return
        print("   ❓ Укажи номер заметки. Например: «удали заметку 2»")

    def _show_games(self, games_data):
        if not games_data:
            print("   📭 У тебя пока нет сохранённых игр.")
            print("   Создай первую — я сразу её увижу!")
            return

        print()
        print(f"   🎮 ТВОИ ИГРЫ ({len(games_data)} шт.):")

        genre_names = {
            "rpg": "🎮 RPG", "horror": "👻 Хоррор", "detective": "🕵️ Детектив",
            "Earth": "🌍 Earth", "Средневековье": "🏰 Средневековье",
            "hero_villain": "⚔️ Герой/Злодей", "friends": "👥 Друзья",
            "action": "💥 Экшен", "survival": "🏕️ Выживание"
        }

        for i, game in enumerate(games_data, 1):
            name = game['name'][:22] + "…" if len(game['name']) > 22 else game['name']
            genre = genre_names.get(game.get('genre_type'), game.get('platform', '—'))
            print(f"   {i}. {name}  {genre}")
        print()

    def _filter_by_genre(self, text, games_data):
        genre_keywords = {
            "rpg": "rpg", "хоррор": "horror", "horror": "horror",
            "детектив": "detective", "earth": "Earth", "земля": "Earth",
            "средневековье": "Средневековье",
            "герой и злодей": "hero_villain", "друзья": "friends",
            "экшен": "action", "выживание": "survival"
        }

        found_genre = None
        for keyword, genre_type in genre_keywords.items():
            if keyword in text:
                found_genre = genre_type
                break

        if not found_genre:
            print("   ❓ Какой жанр искать? Например: «жанр хоррор»")
            return

        if not games_data:
            print("   📭 У тебя пока нет сохранённых игр.")
            return

        filtered = [g for g in games_data if g.get('genre_type') == found_genre]

        genre_names = {
            "rpg": "RPG", "horror": "Хоррор", "detective": "Детектив",
            "Earth": "Earth", "Средневековье": "Средневековье",
            "hero_villain": "Герой и злодей", "friends": "Друзья",
            "action": "Экшен", "survival": "Выживание"
        }

        if not filtered:
            print(f"   📭 Игр в жанре «{genre_names.get(found_genre, found_genre)}» пока нет.")
            return

        print()
        print(f"   🎮 Игры в жанре «{genre_names.get(found_genre, found_genre)}» ({len(filtered)} шт.):")
        for i, game in enumerate(filtered, 1):
            print(f"   {i}. {game['name']}")
        print()

    def _show_plot(self, text, games_data):
        if not games_data:
            print("   📭 У тебя пока нет сохранённых игр.")
            return

        words = text.split()
        trigger_words = ["сюжет", "описание", "расскажи", "про"]
        name_parts = [w for w in words if w not in trigger_words]

        if not name_parts:
            print("   ❓ Про какую игру рассказать? Напиши «сюжет [название]»")
            return

        search_name = " ".join(name_parts).lower()

        found = None
        for game in games_data:
            if search_name in game['name'].lower():
                found = game
                break

        if not found:
            print(f"   ❓ Не нашёл игру с названием похожим на «{' '.join(name_parts)}»")
            return

        print()
        print(f"   📖 СЮЖЕТ: {found['name']}")
        print(f"   📱 Платформа: {found['platform']}")
        print(f"   👤 Возраст: {found.get('age', '—')}")

        gt = found.get('genre_type')

        if gt == "hero_villain":
            print(f"   🧙 Герой: {found.get('hero_name', '—')}")
            print(f"   👿 Злодей: {found.get('villain_name', '—')}")
            print(f"   ⚡ Умение героя: {found.get('hero_skill', '—')}")
            print(f"   💀 Умение злодея: {found.get('villain_skill', '—')}")
            print(f"   📍 Локация: {found.get('location', '—')}")
            print(f"   🎯 Цель: {found.get('objective', '—')}")
        elif gt == "friends":
            print(f"   👥 Друзья: {found.get('name_one', '—')} и {found.get('name_two', '—')}")
            print(f"   📍 Локация: {found.get('location', '—')}")
            print(f"   📖 История: {found.get('history', '—')}")
        elif gt == "action":
            print(f"   🧙 Герой: {found.get('hero_name', '—')}")
            print(f"   🔫 Оружие: {found.get('hero_weapon', '—')}")
            print(f"   👥 Врагов: {found.get('enemy_count', '—')}")
            print(f"   👾 Босс: {found.get('boss_name', '—')}")
            print(f"   📍 Локация: {found.get('location', '—')}")
            print(f"   🎯 Цель: {found.get('objective', '—')}")
        elif gt == "survival":
            print(f"   🧙 Герой: {found.get('hero_name', '—')}")
            print(f"   🍗 Еда: {found.get('food', '—')}")
            print(f"   💧 Вода: {found.get('water', '—')}")
            print(f"   💊 Аптечки: {found.get('medkits', '—')}")
            print(f"   👾 Опасность: {found.get('danger', '—')}")
            print(f"   ⏳ Дней: {found.get('days_goal', '—')}")
        elif gt == "rpg":
            print(f"   🧙 Герой: {found.get('hero_name', '—')} ({found.get('hero_class', '—')})")
            print(f"   💰 Золото: {found.get('starting_gold', '—')}")
            print(f"   👥 Спутник: {found.get('companion', '—')}")
            print(f"   📜 Квест: {found.get('quest', '—')}")
        elif gt == "horror":
            print(f"   🧙 Герой: {found.get('hero_name', '—')}")
            print(f"   👾 Монстр: {found.get('monster', '—')}")
            print(f"   😱 Страх: {found.get('fear_level', '—')}")
            print(f"   🔋 Батарейки: {found.get('batteries', '—')}")
            print(f"   📍 Локация: {found.get('location', '—')}")
            print(f"   🎯 Цель: {found.get('objective', '—')}")
        elif gt == "detective":
            print(f"   🕵️ Детектив: {found.get('detective_name', '—')}")
            print(f"   📍 Локация: {found.get('location', '—')}")
            print(f"   🔍 Преступление: {found.get('crime', '—')}")
            print(f"   👥 Подозреваемых: {found.get('suspect_count', '—')}")
            print(f"   🔎 Улика 1: {found.get('clue_1', '—')}")
            print(f"   🔎 Улика 2: {found.get('clue_2', '—')}")
            print(f"   🔄 Поворот: {found.get('twist', '—')}")
        elif gt == "Earth":
            print(f"   🧙 Воин: {found.get('hero_name', '—')}")
            print(f"   🗡 Оружие: {found.get('weapons', '—')}")
            print(f"   📖 История: {found.get('history', '—')}")
        elif gt == "Средневековье":
            print(f"   👑 Король: {found.get('hero_name', '—')}")
            print(f"   🏰 Королевство: {found.get('kor_name', '—')}")
            print(f"   📖 История: {found.get('history', '—')}")

        print()

    def _show_stats(self, games_data):
        if not games_data:
            print("   📊 Статистика пуста — пока у тебя нет сохранённых игр.")
            return

        total = len(games_data)

        genre_counts = {}
        platform_counts = {}
        for game in games_data:
            gt = game.get('genre_type', 'неизвестно')
            genre_counts[gt] = genre_counts.get(gt, 0) + 1
            pl = game.get('platform', 'неизвестно')
            platform_counts[pl] = platform_counts.get(pl, 0) + 1

        genre_names = {
            "rpg": "RPG", "horror": "Хоррор", "detective": "Детектив",
            "Earth": "Earth", "Средневековье": "Средневековье",
            "hero_villain": "Герой/Злодей", "friends": "Друзья",
            "action": "Экшен", "survival": "Выживание"
        }

        print()
        print(f"   📊 СТАТИСТИКА")
        print(f"   📁 Всего игр: {total}")
        print(f"   📱 Мобайл: {platform_counts.get('Мобайл', 0)}")
        print(f"   💻 ПК: {platform_counts.get('ПК', 0)}")
        print(f"   🔄 Гибрид: {platform_counts.get('Гибрид', 0)}")
        print(f"   ———")
        for gt, count in genre_counts.items():
            name = genre_names.get(gt, gt)
            print(f"   {name}: {count}")
        print()

    def _show_notes(self, notes_data):
        if not notes_data:
            print("   📝 У тебя пока нет заметок.")
            print("   💡 Создать можно через меня: напиши «создать заметку»")
            return

        print()
        print(f"   📝 ТВОИ ЗАМЕТКИ ({len(notes_data)} шт.):")
        print(f"   {'─' * 40}")
        for note in notes_data:
            title = note['title'][:30] + "…" if len(note['title']) > 30 else note['title']
            content_preview = note['content'][:60].replace('\n', ' ') + "…" if len(note['content']) > 60 else note['content'].replace('\n', ' ')
            print(f"   📄 {note['id']}. {title}")
            print(f"      📅 {note.get('created_at', '—')} | 📊 {len(note['content'])} симв.")
            print(f"      {content_preview}")
            print()
        print(f"   💡 Читать: «читай заметку [номер]». Удалить: «удали заметку [номер]»")
        print(f"   💡 Длинные заметки: «читай заметку [номер] --all» для полного просмотра")
        print()


def show_gitfan_boot():
    print()
    print("         ┌──────────────────────────────────────┐")
    print("         │                                      │")
    print("         │         ██████╗ ██╗████████╗         │")
    print("         │        ██╔════╝ ██║╚══██╔══╝         │")
    print("         │        ██║  ███╗██║   ██║            │")
    print("         │        ██║   ██║██║   ██║            │")
    print("         │        ╚██████╔╝██║   ██║            │")
    print("         │         ╚═════╝ ╚═╝   ╚═╝            │")
    print("         │                                      │")
    print("         │           FANTOM REDACTION           │")
    print("         │                                      │")
    print("         │    ┌──────────────────────────┐      │")
    print("         │    │    ╭─────────────────╮    │      │")
    print("         │    │    │                 │    │      │")
    print("         │    │    │   ███████████   │    │      │")
    print("         │    │    │   ███ ███ ███   │    │      │")
    print("         │    │    │   ███████████   │    │      │")
    print("         │    │    │                 │    │      │")
    print("         │    │    │   ███████████   │    │      │")
    print("         │    │    │   ██       ██   │    │      │")
    print("         │    │    │                 │    │      │")
    print("         │    │    ╰─────────────────╯    │      │")
    print("         │    │        ██████            │      │")
    print("         │    │      ██████████          │      │")
    print("         │    │        ██████            │      │")
    print("         │    │        ██████            │      │")
    print("         │    │     ██        ██         │      │")
    print("         │    └──────────────────────────┘      │")
    print("         │                                      │")
    print("         │   ┌──────────────────────────────┐   │")
    print("         │   │  Твой порядок — моя работа   │   │")
    print("         │   └──────────────────────────────┘   │")
    print("         │                                      │")
    print("         └──────────────────────────────────────┘")
    print()
    print("   GitFan online. Версия 2.0.0.")
    print("   Что будем делать?")
    print()