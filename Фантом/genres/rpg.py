import time
import random
import sys
from ui import print_menu


class RPGGenre:

    def __init__(self, game_name, platform, age, id):
        self.game_name = game_name
        self.platform = platform
        self.age = age
        self.id = id
        self.genre_type = "rpg"
        self.hero_name = "Герой"
        self.hero_class = "Воин"
        self.starting_gold = 150
        self.quest = "Спасти мир"
        self.companion = "Верный пес"

    def create(self):
        print("\n=== ШАБЛОН: RPG ===")
        self.hero_name = input("🧙 Имя вашего героя: (0 - отмена) ")
        if self.hero_name == "0":
            return None
        self.hero_class = input("🏹 Класс (воин, маг, лучник): ")

        while True:
            gold_input = input("💰 Начальное золото (число): ")
            if gold_input.isdigit():
                self.starting_gold = int(gold_input)
                break
            print("❌ Пожалуйста, введите число.")

        self.quest = input("📜 Главный квест: ")
        self.companion = input("👥 Имя спутника: ")

        print(f"\n✅ Игра '{self.game_name}' успешно создана!")
        print(f"📜 Описание: Вы — {self.hero_name}, класс {self.hero_class}.")
        print(f"Ваш спутник — {self.companion}. Главный квест: {self.quest}.")

        return self.get_game_data()

    def get_game_data(self):
        return {
            "name": self.game_name,
            "platform": self.platform,
            "genre_type": self.genre_type,
            "hero_name": self.hero_name,
            "hero_class": self.hero_class,
            "starting_gold": self.starting_gold,
            "quest": self.quest,
            "companion": self.companion,
            "age": self.age,
            "id": self.id
        }

    def _print_slow(self, text, delay=0.04):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

    def test(self):
        print_menu("🎮 ТЕСТОВЫЙ РЕЖИМ", [])

        player_hp = 100
        player_gold = int(self.starting_gold)
        player_weapon = "Кулаки"
        weapon_dmg = 10
        ammo = 0

        weapon_shop = {
            "1": {"name": "Стальной клинок", "cost": 50, "dmg": 25, "need_ammo": False},
            "2": {"name": "Заряженный арбалет", "cost": 100, "dmg": 45, "need_ammo": True},
            "3": {"name": "Магический посох", "cost": 150, "dmg": 80, "need_ammo": False}
        }

        self._print_slow(f"⏳ Запуск вселенной '{self.game_name}'...")
        time.sleep(1)
        self._print_slow(f"\nВы — {self.hero_name}, отважный {self.hero_class}. Ваша цель: {self.quest}.")
        self._print_slow(f"Вместе со своим спутником по имени {self.companion} вы подходите к городским воротам.")
        time.sleep(1.5)
        self._print_slow(f"\nПеред выходом в опасные земли к вам подбегает местный торговец:")
        self._print_slow(f"— Эй, {self.hero_name}! Путь впереди опасен. Купи оружие, пока цел!")
        time.sleep(1.5)

        while True:
            print(f"\n=== ВАШ СТАТУС: Здоровье: {player_hp} | Золото: {player_gold} | Оружие: {player_weapon} ===")
            print_menu("🏪 ЛАВКА ОРУЖЕЙНИКА", [
                ("1", f"Стальной клинок (Урон: 25) — 50 золота"),
                ("2", f"Заряженный арбалет (Урон: 45) — 100 золота"),
                ("3", f"Магический посох (Урон: 80) — 150 золота"),
                ("4", f"Купить болты для арбалета (5 шт.) — 30 золота"),
                ("5", f"Выйти из магазина и продолжить путь")
            ])

            choice = input("👉 Ваш выбор: ").strip()
            if choice in ["1", "2", "3"]:
                item = weapon_shop[choice]
                if player_gold >= item["cost"]:
                    player_gold -= item["cost"]
                    player_weapon = item["name"]
                    weapon_dmg = item["dmg"]
                    self._print_slow(f"🛒 Вы экипировали: {item['name']}!")
                else:
                    self._print_slow("❌ Недостаточно золота!")
            elif choice == "4":
                if player_gold >= 30:
                    player_gold -= 30
                    ammo += 5
                    self._print_slow(f"🛒 Куплено 5 болтов. Всего: {ammo} шт.")
                else:
                    self._print_slow("❌ Недостаточно золота на боеприпасы!")
            elif choice == "5":
                self._print_slow("\nВы прощаетесь с торговцем и выходите на опасную тропу.")
                break
            else:
                print("❓ Неизвестная команда.")
            time.sleep(1)

        time.sleep(1.5)
        self._print_slow(f"\nПройдя через густой туман, {self.hero_name} и {self.companion} слышат жуткий рык.")
        self._print_slow("Из лесной чащи на вас выскакивает огромный Огр-Людоед!")
        time.sleep(2)

        print_menu("❓ ЧТО БУДЕТЕ ДЕЛАТЬ?", [
            ("1", "Сразиться лицом к лицу"),
            ("2", f"Приказать {self.companion} отвлечь врага и откупиться (25 золота)")
        ])

        action = input("👉 Ваш выбор: ").strip()

        if action == "2":
            if player_gold >= 25:
                player_gold -= 25
                self._print_slow(f"\n🤝 {self.companion} бросает в сторону мешок с едой и золотом.")
                self._print_slow("Огр отвлекается на добычу, и вы успешно обходите его стороной!")
                self._print_slow(f"Вы сохранили жизнь, но у вас осталось {player_gold} золота. Тест завершен успешно!")
                return
            else:
                self._print_slow("\n❌ У вас нет 25 золота! Огр замечает вашу панику и нападает!")
                time.sleep(1)

        if action == "1" or action == "2":
            monster_hp = 110
            self._print_slow(f"\n⚔️ НАЧАЛСЯ БОЙ! Здоровье Огра: {monster_hp}")
            time.sleep(1)

            while monster_hp > 0 and player_hp > 0:
                print(f"\nВаше HP: {player_hp} | Оружие: {player_weapon} (Болты: {ammo}) | HP Огра: {monster_hp}")
                print_menu("ВАШ ХОД", [
                    ("1", "Атаковать оружием"),
                    ("2", "Использовать исцеляющее заклинание (+30 HP)")
                ])

                fight_choice = input("👉 Действие: ").strip()

                if fight_choice == "1":
                    if player_weapon == "Заряженный арбалет" and ammo <= 0:
                        self._print_slow("💥 Щелк! Стрелы закончились! Вы бьете врага прикладом!")
                        current_dmg = 8
                    else:
                        if player_weapon == "Заряженный арбалет":
                            ammo -= 1
                        current_dmg = weapon_dmg

                    hit_chance = random.random()
                    if hit_chance < 0.15:
                        self._print_slow("💨 Промах! Огр увернулся от вашего удара.")
                    elif hit_chance > 0.85:
                        current_dmg = int(current_dmg * 1.5)
                        monster_hp -= current_dmg
                        self._print_slow(f"🔥 КРИТИЧЕСКИЙ УДАР! Вы нанесли {current_dmg} урона!")
                    else:
                        monster_hp -= current_dmg
                        self._print_slow(f"⚔️ Удар! Вы нанесли {current_dmg} урона.")

                elif fight_choice == "2":
                    player_hp = min(100, player_hp + 30)
                    self._print_slow(f"💚 Вы восстановили здоровье! Текущее HP: {player_hp}")
                else:
                    print("Вы замешкались и пропустили ход!")

                if monster_hp > 0:
                    time.sleep(0.8)
                    monster_dmg = random.randint(15, 25)
                    player_hp -= monster_dmg
                    self._print_slow(f"👹 Огр замахнулся дубиной и нанес вам {monster_dmg} урона!")
                time.sleep(0.8)

            print("\n==============================")
            if player_hp > 0:
                self._print_slow(f"🎉 ПОБЕДА! {self.hero_name} и {self.companion} одолели чудовище!")
                self._print_slow(f"Вы завершили квест: '{self.quest}' и стали легендой!")
            else:
                self._print_slow("💀 Вы погибли... Огр оказался сильнее.")
                self._print_slow("Попробуйте купить более мощное снаряжение при следующем тесте.")
            print("==============================")

    def load_and_test(self, data):
        for key, value in data.items():
            setattr(self, key, value)
        self.test()