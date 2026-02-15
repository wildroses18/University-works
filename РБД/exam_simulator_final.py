import random
import json
import os
from datetime import datetime
from collections import defaultdict

class Question:
    """Класс для представления вопроса"""
    def __init__(self, id, text, options, correct_answers, question_type):
        self.id = id
        self.text = text
        self.options = options
        self.correct_answers = str(correct_answers)
        self.question_type = question_type
        self.shuffled_options = None
        self.mapping = None  # Для хранения соответствия после перемешивания
        self.total_attempts = 0
        self.correct_attempts = 0
        self.last_answered = None  # Дата последнего ответа

class ExamSimulator:
    """Основной класс для эмуляции экзамена"""

    def __init__(self, questions_file='questions.json'):
        self.questions = []
        self.stats_file = 'exam_statistics.json'
        self.questions_file = questions_file
        self.load_questions()
        self.load_statistics()
        self.wrong_answers = set()  # Множество ID вопросов с ошибками
        self.unanswered_questions = set()  # Множество ID неотвеченных вопросов
        print(f"Загружено {len(self.questions)} вопросов из банка")
        self.update_unanswered_questions()

    def load_questions(self):
        """Загрузка вопросов из JSON файла"""
        try:
            with open(self.questions_file, 'r', encoding='utf-8') as f:
                questions_data = json.load(f)

            for q_data in questions_data:
                question = Question(
                    id=q_data["id"],
                    text=q_data["text"],
                    options=q_data["options"],
                    correct_answers=q_data["correct_answers"],
                    question_type=q_data["type"]
                )
                self.questions.append(question)

        except FileNotFoundError:
            print(f"Файл {self.questions_file} не найден!")
            print("Создайте файл questions.json с вопросами")
            exit(1)
        except Exception as e:
            print(f"Ошибка загрузки вопросов: {e}")
            exit(1)

    def load_statistics(self):
        """Загрузка статистики из файла"""
        if os.path.exists(self.stats_file):
            try:
                with open(self.stats_file, 'r', encoding='utf-8') as f:
                    stats = json.load(f)

                for stat in stats:
                    question = self.get_question_by_id(stat['id'])
                    if question:
                        question.total_attempts = stat.get('total_attempts', 0)
                        question.correct_attempts = stat.get('correct_attempts', 0)
                        question.last_answered = stat.get('last_answered')
            except Exception as e:
                print(f"Не удалось загрузить статистику. Начинаем с нуля. Ошибка: {e}")

    def save_statistics(self):
        """Сохранение статистики в файл"""
        stats = []
        for question in self.questions:
            stat_item = {
                'id': question.id,
                'total_attempts': question.total_attempts,
                'correct_attempts': question.correct_attempts
            }
            if question.last_answered:
                stat_item['last_answered'] = question.last_answered
            stats.append(stat_item)

        try:
            with open(self.stats_file, 'w', encoding='utf-8') as f:
                json.dump(stats, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Ошибка сохранения статистики: {e}")

    def update_unanswered_questions(self):
        """Обновление списка неотвеченных вопросов"""
        self.unanswered_questions.clear()
        for question in self.questions:
            if question.total_attempts == 0:
                self.unanswered_questions.add(question.id)

    def get_question_by_id(self, question_id):
        """Поиск вопроса по ID"""
        for question in self.questions:
            if question.id == question_id:
                return question
        return None

    def shuffle_question_options(self, question):
        """Перемешивает варианты ответов для вопроса"""
        if question.question_type == "matching":
            # Для соответствия не перемешиваем, так как важен порядок
            question.shuffled_options = question.options
            return question

        if question.question_type in ["single", "multiple"]:
            # Создаем список пар (оригинальный индекс, текст)
            original_options = question.options if isinstance(question.options, list) else []
            items = list(enumerate(original_options, 1))  # (индекс, текст)

            # Перемешиваем
            random.shuffle(items)

            # Создаем новые варианты и маппинг
            shuffled_options = [text for _, text in items]
            question.shuffled_options = shuffled_options

            # Создаем маппинг старых индексов на новые
            old_to_new = {}
            for new_idx, (old_idx, _) in enumerate(items, 1):
                old_to_new[str(old_idx)] = str(new_idx)

            # Преобразуем правильные ответы
            if question.question_type == "single":
                # Для одиночного выбора
                question.mapping = old_to_new.get(question.correct_answers, "")
            else:
                # Для множественного выбора - сортируем и преобразуем
                correct_digits = list(str(question.correct_answers))
                mapped_digits = [old_to_new[d] for d in correct_digits if d in old_to_new]
                question.mapping = "".join(sorted(mapped_digits))

        return question

    def display_question(self, question, question_num, total_questions):
        """Отображение вопроса на экране"""
        print(f"\n{'='*60}")
        print(f"Вопрос {question_num} из {total_questions}:")
        print(f"{'='*60}")
        print(f"{question.text}")
        print(f"[ID вопроса в банке: {question.id}]")

        # Показываем статистику по этому вопросу, если есть
        if question.total_attempts > 0:
            percentage = (question.correct_attempts / question.total_attempts) * 100
            print(f"[Статистика: {question.correct_attempts}/{question.total_attempts} правильных ({percentage:.1f}%)]")

        print("-" * 60)

        if question.question_type == "matching":
            print("Левая часть:")
            for i, left in enumerate(question.options['left'], 1):
                print(f"  {i}. {left}")

            print("\nПравая часть:")
            for i, right in enumerate(question.options['right'], 1):
                print(f"  {i}. {right}")

            print(f"\nВведите {len(question.options['left'])} цифр для соответствия (например, 123):")

        elif question.question_type == "multiple":
            print("(Можно выбрать несколько вариантов ответа)")
            print("Введите номера правильных ответов одним числом (например, 134):")
            for i, option in enumerate(question.shuffled_options, 1):
                print(f"  {i}. {option}")

        else:  # single choice
            for i, option in enumerate(question.shuffled_options, 1):
                print(f"  {i}. {option}")
            print("\nВведите номер правильного ответа:")

    def validate_answer(self, user_answer, question):
        """Проверка ответа пользователя"""
        user_answer = user_answer.strip()

        if question.question_type == "matching":
            if len(user_answer) != len(question.options['left']):
                return False, f"Должно быть {len(question.options['left'])} цифр"

            if not user_answer.isdigit():
                return False, "Ответ должен содержать только цифры"

            # Проверяем, что все цифры в допустимом диапазоне
            for char in user_answer:
                if int(char) < 1 or int(char) > len(question.options['right']):
                    return False, f"Цифры должны быть от 1 до {len(question.options['right'])}"

            # Проверяем правильность соответствия
            correct_answer = str(question.correct_answers)
            return user_answer == correct_answer, None

        elif question.question_type == "multiple":
            if not user_answer.isdigit():
                return False, "Ответ должен содержать только цифры"

            # Проверяем, что все цифры в допустимом диапазоне
            for char in user_answer:
                if int(char) < 1 or int(char) > len(question.shuffled_options):
                    return False, f"Цифры должны быть от 1 до {len(question.shuffled_options)}"

            # Сортируем цифры для сравнения
            user_sorted = "".join(sorted(user_answer))
            correct_sorted = question.mapping

            return user_sorted == correct_sorted, None

        else:  # single choice
            if not user_answer.isdigit():
                return False, "Ответ должен содержать только цифры"

            if len(user_answer) != 1:
                return False, "Нужен только один ответ"

            if int(user_answer) < 1 or int(user_answer) > len(question.shuffled_options):
                return False, f"Ответ должен быть от 1 до {len(question.shuffled_options)}"

            return user_answer == question.mapping, None

    def get_correct_answer_text(self, question):
        """Форматирование текста правильного ответа для вывода"""
        if question.question_type == "matching":
            result = "Правильное соответствие:\n"
            correct_answer = str(question.correct_answers)
            for i, left in enumerate(question.options['left'], 1):
                right_index = int(correct_answer[i-1]) - 1
                right_text = question.options['right'][right_index]
                result += f"  {i}. {left} → {right_text}\n"
            return result

        elif question.question_type == "single":
            if question.mapping and question.shuffled_options:
                answer_num = int(question.mapping)
                answer_text = question.shuffled_options[answer_num-1]
                return f"Правильный ответ: {answer_num}. {answer_text}"
            return f"Правильный ответ: {question.correct_answers}"

        else:  # multiple
            if question.mapping and question.shuffled_options:
                result = "Правильные ответы: "
                answers = []
                for ans_num in sorted(question.mapping):
                    answer_num = int(ans_num)
                    answers.append(f"{answer_num}. {question.shuffled_options[answer_num-1]}")
                return result + ", ".join(answers)
            return f"Правильные ответы: {question.correct_answers}"

    def calculate_grade(self, score, max_score=20):
        """Расчет оценки по системе: 10-14=3, 15-19=4, 20=5"""
        if max_score == 0:
            return "Нет данных"

        if score == 20:
            return "5 (Отлично)"
        elif score >= 15:
            return "4 (Хорошо)"
        elif score >= 10:
            return "3 (Удовлетворительно)"
        else:
            return "2 (Неудовлетворительно)"

    def take_exam(self, exam_questions, show_grade=True, mode_name=""):
        """Проведение экзамена по заданному списку вопросов"""
        if not exam_questions:
            print("Нет вопросов для тестирования!")
            return 0

        score = 0

        for i, question in enumerate(exam_questions, 1):
            # Перемешиваем варианты для каждого вопроса
            question = self.shuffle_question_options(question)

            self.display_question(question, i, len(exam_questions))

            while True:
                user_answer = input("\nВаш ответ: ").strip()
                is_correct, error_message = self.validate_answer(user_answer, question)

                if error_message:
                    print(f"Ошибка: {error_message}. Попробуйте еще раз.")
                    continue
                break

            # Обновляем статистику
            original_question = self.get_question_by_id(question.id)
            if original_question:
                original_question.total_attempts += 1
                original_question.last_answered = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                if is_correct:
                    original_question.correct_attempts += 1
                    score += 1
                else:
                    # Добавляем в список ошибок
                    self.wrong_answers.add(question.id)

            # Выводим результат
            if is_correct:
                print("✅ Верно!")
            else:
                print("❌ Неверно!")
                print(self.get_correct_answer_text(question))

            if i < len(exam_questions):
                input("\nНажмите Enter для следующего вопроса...")

        # Обновляем список неотвеченных вопросов
        self.update_unanswered_questions()

        # Выводим итоговый результат
        print("\n" + "="*60)
        print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО!")
        if mode_name:
            print(f"Режим: {mode_name}")
        print("="*60)
        print(f"Правильных ответов: {score} из {len(exam_questions)}")
        print(f"Неправильных ответов: {len(exam_questions) - score}")
        print(f"Процент правильных: {(score/len(exam_questions))*100:.1f}%")

        if show_grade and len(exam_questions) == 20:
            grade = self.calculate_grade(score, len(exam_questions))
            print(f"Оценка: {grade}")

        print("="*60)

        self.save_statistics()
        return score

    def generate_exam_ticket(self, num_questions=20):
        """Генерация экзаменационного билета с заданным количеством вопросов"""
        if len(self.questions) < num_questions:
            print(f"В банке только {len(self.questions)} вопросов. Используем все доступные.")
            num_questions = len(self.questions)

        # Выбираем случайные вопросы без повторений
        if num_questions < len(self.questions):
            selected_questions = random.sample(self.questions, num_questions)
        else:
            selected_questions = self.questions.copy()
            random.shuffle(selected_questions)

        return selected_questions

    def get_unanswered_questions(self):
        """Получение вопросов, на которые еще не было ответов"""
        unanswered_q = []
        for q_id in self.unanswered_questions:
            question = self.get_question_by_id(q_id)
            if question:
                unanswered_q.append(question)
        return unanswered_q

    def get_wrong_questions(self):
        """Получение вопросов, на которые были даны неправильные ответы"""
        wrong_q = []
        for q_id in self.wrong_answers:
            question = self.get_question_by_id(q_id)
            if question:
                wrong_q.append(question)
        return wrong_q

    def standard_exam(self):
        """Стандартный экзамен - 20 случайных вопросов"""
        if len(self.questions) < 20:
            print(f"\n⚠️  В банке только {len(self.questions)} вопросов")
            print("Добавьте больше вопросов или выберите тестирование по всему банку")
            input("\nНажмите Enter для продолжения...")
            return

        print("\n" + "="*60)
        print("СТАНДАРТНЫЙ ЭКЗАМЕН")
        print("="*60)
        print("Билет состоит из 20 случайных вопросов")
        print("Вопросы не повторяются в ходе одного билета")
        print("\nСистема оценивания:")
        print("10-14 баллов - 3")
        print("15-19 баллов - 4")
        print("20 баллов - 5")
        print("="*60)

        input("\nНажмите Enter для начала экзамена...")

        exam_questions = self.generate_exam_ticket(20)
        self.take_exam(exam_questions, show_grade=True, mode_name="Стандартный экзамен")

    def all_questions_test(self):
        """Тестирование по всем вопросам банка"""
        print("\n" + "="*60)
        print("ТЕСТИРОВАНИЕ ПО ВСЕМУ БАНКУ ВОПРОСОВ")
        print("="*60)
        print(f"Будет задано {len(self.questions)} вопросов")
        print("Оценка не выставляется, только количество правильных ответов")
        print("="*60)

        input("\nНажмите Enter для начала тестирования...")

        # Перемешиваем все вопросы
        all_questions = self.questions.copy()
        random.shuffle(all_questions)

        self.take_exam(all_questions, show_grade=False, mode_name="Все вопросы")

    def error_questions_test(self):
        """Тестирование по вопросам с ошибками"""
        wrong_questions = self.get_wrong_questions()

        if not wrong_questions:
            print("\n" + "="*60)
            print("РАБОТА НАД ОШИБКАМИ")
            print("="*60)
            print("Пока нет вопросов с ошибками!")
            print("Сначала пройдите тестирование, чтобы накопить ошибки")
            print("="*60)
            input("\nНажмите Enter для возврата в меню...")
            return

        print("\n" + "="*60)
        print("РАБОТА НАД ОШИБКАМИ")
        print("="*60)
        print(f"Найдено {len(wrong_questions)} вопросов с ошибками")
        print("Оценка не выставляется, только количество правильных ответов")
        print("="*60)

        input("\nНажмите Enter для начала работы над ошибками...")

        # Перемешиваем вопросы с ошибками
        random.shuffle(wrong_questions)
        self.take_exam(wrong_questions, show_grade=False, mode_name="Работа над ошибками")

    def new_questions_test(self):
        """Тестирование по неотвеченным вопросам"""
        unanswered_questions = self.get_unanswered_questions()

        if not unanswered_questions:
            print("\n" + "="*60)
            print("НОВЫЕ ВОПРОСЫ")
            print("="*60)
            print("Поздравляем! Вы ответили на все вопросы в банке!")
            print("Теперь можно пройти тестирование по всем вопросам или поработать над ошибками")
            print("="*60)
            input("\nНажмите Enter для возврата в меню...")
            return

        print("\n" + "="*60)
        print("НОВЫЕ ВОПРОСЫ")
        print("="*60)
        print(f"Найдено {len(unanswered_questions)} вопросов, на которые вы еще не отвечали")
        print("Оценка не выставляется, только количество правильных ответов")
        print("="*60)

        # Даем выбор: все новые вопросы или ограниченное количество
        print(f"\n1. Пройти все {len(unanswered_questions)} новых вопросов")
        print("2. Выбрать количество новых вопросов")

        choice = input("Выберите вариант (1-2): ").strip()

        if choice == '1':
            num_questions = len(unanswered_questions)
            selected_questions = unanswered_questions.copy()
        elif choice == '2':
            try:
                num_questions = int(input(f"Сколько новых вопросов вы хотите пройти (1-{len(unanswered_questions)})? "))
                if 1 <= num_questions <= len(unanswered_questions):
                    selected_questions = random.sample(unanswered_questions, num_questions)
                else:
                    print(f"Введите число от 1 до {len(unanswered_questions)}")
                    input("\nНажмите Enter для возврата в меню...")
                    return
            except ValueError:
                print("Пожалуйста, введите число.")
                input("\nНажмите Enter для возврата в меню...")
                return
        else:
            print("Неверный выбор.")
            input("\nНажмите Enter для возврата в меню...")
            return

        input("\nНажмите Enter для начала тестирования...")

        # Перемешиваем новые вопросы
        random.shuffle(selected_questions)
        self.take_exam(selected_questions, show_grade=False, mode_name="Новые вопросы")

    def custom_test(self):
        """Тестирование по произвольному количеству вопросов"""
        try:
            total = len(self.questions)
            print(f"\nВ банке {total} вопросов.")
            num = int(input(f"Сколько вопросов вы хотите пройти (1-{total})? "))

            if 1 <= num <= total:
                show_grade = input("Показывать оценку? (да/нет): ").lower() not in ['нет', 'no', 'n']

                exam_questions = self.generate_exam_ticket(num)
                mode_name = f"Пользовательский тест ({num} вопросов)"
                self.take_exam(exam_questions, show_grade=show_grade, mode_name=mode_name)
            else:
                print(f"Введите число от 1 до {total}")
        except ValueError:
            print("Пожалуйста, введите число.")

    def show_statistics(self):
        """Показать статистику по всем вопросам"""
        print("\n" + "="*60)
        print("СТАТИСТИКА ОТВЕТОВ")
        print("="*60)

        total_attempts = sum(q.total_attempts for q in self.questions)
        total_correct = sum(q.correct_attempts for q in self.questions)
        unanswered_count = len(self.unanswered_questions)

        if total_attempts > 0:
            total_percentage = (total_correct / total_attempts) * 100
            print(f"Всего ответов: {total_attempts}")
            print(f"Правильных: {total_correct}")
            print(f"Неправильных: {total_attempts - total_correct}")
            print(f"Общий процент: {total_percentage:.1f}%")

        print(f"\nНеотвеченных вопросов: {unanswered_count}")
        print(f"Вопросов с ошибками: {len(self.wrong_answers)}")

        # Вопросы с самой низкой успеваемостью
        questions_with_stats = [q for q in self.questions if q.total_attempts > 0]

        if questions_with_stats:
            print("\nСамые сложные вопросы (самый низкий процент правильных):")
            sorted_questions = sorted(
                questions_with_stats,
                key=lambda x: (x.correct_attempts / x.total_attempts) if x.total_attempts > 0 else 0
            )

            for i, question in enumerate(sorted_questions[:5], 1):
                percentage = (question.correct_attempts / question.total_attempts) * 100
                print(f"{i}. Вопрос ID {question.id}: {percentage:.1f}% правильных")

        print("="*60)

    def reset_statistics(self):
        """Сброс статистики"""
        confirmation = input("\nСбросить всю статистику? (да/нет): ")
        if confirmation.lower() in ['да', 'yes', 'y']:
            for question in self.questions:
                question.total_attempts = 0
                question.correct_attempts = 0
                question.last_answered = None
            self.wrong_answers.clear()
            self.update_unanswered_questions()
            self.save_statistics()
            print("Статистика сброшена!")
        else:
            print("Сброс отменен.")

def main():
    """Главная функция программы"""
    simulator = ExamSimulator()

    while True:
        print("\n" + "="*60)
        print("ЭМУЛЯТОР ЭКЗАМЕНА ПО БАЗАМ ДАННЫХ")
        print(f"Вопросов в банке: {len(simulator.questions)}")

        # Показываем статистику по новым вопросам и ошибкам
        stats_info = []
        if simulator.unanswered_questions:
            stats_info.append(f"Новых: {len(simulator.unanswered_questions)}")
        if simulator.wrong_answers:
            stats_info.append(f"Ошибок: {len(simulator.wrong_answers)}")

        if stats_info:
            print("Статистика: " + " | ".join(stats_info))

        print("="*60)
        print("1. Стандартный экзамен (20 вопросов с оценкой)")
        print("2. Все вопросы из банка (без оценки)")
        print("3. Работа над ошибками (только вопросы с ошибками)")
        print("4. Новые вопросы (только неотвеченные вопросы)")
        print("5. Пользовательский тест (N случайных вопросов)")
        print("6. Показать статистику")
        print("7. Сбросить статистику")
        print("8. Выйти из программы")
        print("="*60)

        choice = input("Выберите действие (1-8): ").strip()

        if choice == '1':
            simulator.standard_exam()
            input("\nНажмите Enter для возврата в меню...")

        elif choice == '2':
            simulator.all_questions_test()
            input("\nНажмите Enter для возврата в меню...")

        elif choice == '3':
            simulator.error_questions_test()

        elif choice == '4':
            simulator.new_questions_test()

        elif choice == '5':
            simulator.custom_test()
            input("\nНажмите Enter для возврата в меню...")

        elif choice == '6':
            simulator.show_statistics()
            input("\nНажмите Enter для возврата в меню...")

        elif choice == '7':
            simulator.reset_statistics()
            input("\nНажмите Enter для возврата в меню...")

        elif choice == '8':
            print("Сохранение статистики...")
            simulator.save_statistics()
            print("До свидания!")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")

# Запуск программы
if __name__ == "__main__":
    main()