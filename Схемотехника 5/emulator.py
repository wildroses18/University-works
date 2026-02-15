# ===== РАБОЧИЙ ЭМУЛЯТОР =====

class WorkingCPU:
    def __init__(self):
        self.mem = [0] * 1024
        self.RF = [0] * 16
        self.pc = 0
        self.halted = False
        self.steps = 0
        
    def load_program(self, program):
        """Загружает программу"""
        self.program = program
        
    def execute(self):
        """Выполняет одну команду"""
        if self.pc >= len(self.program) or self.halted:
            return False
            
        line = self.program[self.pc].strip()
        if not line:
            self.pc += 1
            return True
            
        parts = line.split()
        if not parts:
            self.pc += 1
            return True
            
        cmd = parts[0]
        
        try:
            if cmd == 'NOP':
                self.pc += 1
                
            elif cmd == 'LTM':
                literal = int(parts[1].rstrip(','))
                adr_m = int(parts[2].rstrip(','))
                self.mem[adr_m] = literal
                self.pc += 1
                
            elif cmd == 'MTR':
                adr_r1 = int(parts[1].rstrip(','))
                adr_m = int(parts[2].rstrip(','))
                self.RF[adr_r1] = self.mem[adr_m]
                self.pc += 1
                
            elif cmd == 'RTR':
                adr_r1 = int(parts[1].rstrip(','))
                adr_r2 = int(parts[2].rstrip(','))
                self.RF[adr_r1] = self.RF[adr_r2]
                self.pc += 1
                
            elif cmd == 'RTM':
                adr_r1 = int(parts[1].rstrip(','))
                adr_m = int(parts[2].rstrip(','))
                self.mem[adr_m] = self.RF[adr_r1]
                self.pc += 1
                
            elif cmd == 'SUM':
                adr_r1 = int(parts[1].rstrip(','))
                adr_r2 = int(parts[2].rstrip(','))
                adr_r3 = int(parts[3].rstrip(','))
                self.RF[adr_r3] = self.RF[adr_r1] + self.RF[adr_r2]
                self.pc += 1
                
            elif cmd == 'MUL':
                adr_r1 = int(parts[1].rstrip(','))
                adr_r2 = int(parts[2].rstrip(','))
                adr_r3 = int(parts[3].rstrip(','))
                self.RF[adr_r3] = self.RF[adr_r1] * self.RF[adr_r2]
                self.pc += 1
                
            elif cmd == 'LESS':
                adr_r1 = int(parts[1].rstrip(','))
                adr_r2 = int(parts[2].rstrip(','))
                adr_r3 = int(parts[3].rstrip(','))
                self.RF[adr_r3] = 1 if self.RF[adr_r1] < self.RF[adr_r2] else 0
                self.pc += 1
                
            elif cmd == 'JUMP_EQ':
                adr_r1 = int(parts[1].rstrip(','))
                adr_r2 = int(parts[2].rstrip(','))
                adr_to_jump = int(parts[3].rstrip(','))
                if self.RF[adr_r1] == self.RF[adr_r2]:
                    self.pc = adr_to_jump
                else:
                    self.pc += 1
                    
            elif cmd == 'JMP':
                adr_to_jump = int(parts[1].rstrip(','))
                self.pc = adr_to_jump
                
            else:
                print(f"Неизвестная команда: {cmd}")
                self.halted = True
                
        except (ValueError, IndexError) as e:
            print(f"Ошибка выполнения команды: {line}")
            print(f"Ошибка: {e}")
            self.halted = True
            
        self.steps += 1
        return True
    
    def run(self, max_steps=500000):
        """Запускает выполнение"""
        while self.steps < max_steps and self.execute():
            # Прогресс каждые 50000 шагов
            if self.steps % 50000 == 0:
                a, b, c = self.RF[0], self.RF[1], self.RF[2]
                print(f"Шагов: {self.steps:6d}, a={a:3d}, b={b:3d}, c={c:3d}")
                
            # Проверка на завершение (программа в FINISH)
            if self.pc >= len(self.program):
                break
                
        if self.steps >= max_steps:
            print(f"\nДостигнут максимум шагов: {max_steps}")
        else:
            print(f"\nПрограмма завершена за {self.steps} шагов")
            
        return self.steps
    
    def print_state(self):
        """Выводит состояние процессора"""
        print(f"\nСостояние после {self.steps} шагов:")
        print(f"PC: {self.pc}")
        print(f"Команда: {self.program[self.pc] if self.pc < len(self.program) else 'END'}")
        print(f"a={self.RF[0]}, b={self.RF[1]}, c={self.RF[2]}")
        print(f"mem[0:10] = {self.mem[:10]}")


# ===== ИСПРАВЛЕННАЯ ПРОГРАММА С ПРАВИЛЬНЫМИ УСЛОВИЯМИ =====

fixed_pythagoras = [
    # === ИНИЦИАЛИЗАЦИЯ ===
    "LTM 100, 0",      # 0: N = 100
    "LTM 1, 1",        # 1: a = 1
    "LTM 1, 2",        # 2: b = 1
    "LTM 1, 3",        # 3: c = 1
    "LTM 5, 4",        # 4: free_ptr = 5
    
    # Константы
    "LTM 1, 100",      # 5: константа 1
    "LTM 100, 101",    # 6: константа 100
    
    # Загружаем константы в регистры
    "MTR 8, 100",      # 7: RF[8] = 1 (для инкремента и сравнения)
    "MTR 9, 101",      # 8: RF[9] = 100 (N)
    
    # Загружаем a в регистр
    "MTR 0, 1",        # 9: RF[0] = a = 1
    
    # === ВНЕШНИЙ ЦИКЛ ПО A (LOOP_A: адрес 10) ===
    # b = a (подготовка к внутреннему циклу)
    "RTR 1, 0",        # 10: RF[1] = a (b = a)
    "RTM 1, 2",        # 11: mem[2] = b
    
    # === ВНУТРЕННИЙ ЦИКЛ ПО B (LOOP_B: адрес 12) ===
    # b = b + 1
    "SUM 1, 8, 1",     # 12: b = b + 1
    "RTM 1, 2",        # 13: mem[2] = b
    
    # Проверка: если b >= 100, выходим из цикла B
    "LESS 1, 9, 10",   # 14: RF[10] = (b < 100) ? 1 : 0
    "JUMP_EQ 10, 8, 18", # 15: если RF[10] == 1 (b < 100), прыгаем на 18
    "JMP 46",          # 16: иначе (b >= 100) выходим из цикла B (на 46)
    
    # CONTINUE_B (адрес 18) - b < 100, продолжаем
    # Вычисляем квадраты
    "MUL 0, 0, 3",     # 18: RF[3] = a²
    "MUL 1, 1, 4",     # 19: RF[4] = b²
    "SUM 3, 4, 5",     # 20: RF[5] = a² + b²
    
    # c = b (а не b+1, потому что c должно быть > b)
    "RTR 2, 1",        # 21: c = b (RF[2] = RF[1])
    "SUM 2, 8, 2",     # 22: c = c + 1 (теперь c = b + 1)
    "RTM 2, 3",        # 23: mem[3] = c
    
    # === ВНУТРЕННИЙ ЦИКЛ ПО C (LOOP_C: адрес 24) ===
    # Проверка: если c >= 100, выходим из цикла C
    "LESS 2, 9, 10",   # 24: RF[10] = (c < 100) ? 1 : 0
    "JUMP_EQ 10, 8, 28", # 25: если c < 100, прыгаем на 28
    "JMP 44",          # 26: иначе выходим из цикла C (на 44)
    
    # CONTINUE_C (адрес 28) - c < 100, продолжаем
    "MUL 2, 2, 6",     # 28: RF[6] = c²
    
    # Проверка: если a² + b² == c², нашли тройку
    "JUMP_EQ 5, 6, 52", # 29: если равны, прыгаем на обработчик (52)
    
    # c = c + 1
    "SUM 2, 8, 2",     # 30: c = c + 1
    "RTM 2, 3",        # 31: mem[3] = c
    "JMP 24",          # 32: возврат к началу цикла C
    
    # END_LOOP_C (адрес 44) - выходим из цикла C
    "JMP 12",          # 44: возврат к началу цикла B
    
    # END_LOOP_B (адрес 46) - выходим из цикла B
    # a = a + 1
    "SUM 0, 8, 0",     # 46: a = a + 1
    "RTM 0, 1",        # 47: mem[1] = a
    
    # Проверка: если a >= 99, завершаем программу (a < b < c, поэтому a максимум 97)
    "LESS 0, 9, 10",   # 48: RF[10] = (a < 100) ? 1 : 0
    "JUMP_EQ 10, 8, 10", # 49: если a < 100, продолжаем цикл A
    
    # FINISH (конец программы)
    "NOP",             # 50: метка FINISH
    "JMP 50",          # 51: бесконечный цикл
    
    # === ОБРАБОТКА НАЙДЕННОЙ ТРОЙКИ (FOUND: адрес 52) ===
    "MTR 10, 4",       # 52: RF[10] = free_ptr
    
    # Сохраняем a
    "RTM 0, 10",       # 53: mem[free_ptr] = a
    "SUM 10, 8, 10",   # 54: free_ptr++
    
    # Сохраняем b
    "RTM 1, 10",       # 55: mem[free_ptr] = b
    "SUM 10, 8, 10",   # 56: free_ptr++
    
    # Сохраняем c
    "RTM 2, 10",       # 57: mem[free_ptr] = c
    "SUM 10, 8, 10",   # 58: free_ptr++
    
    # Сохраняем обновленный free_ptr
    "RTM 10, 4",       # 59: mem[4] = free_ptr
    
    # Продолжаем цикл: c = c + 1 и проверяем снова
    "SUM 2, 8, 2",     # 60: c = c + 1
    "RTM 2, 3",        # 61: mem[3] = c
    "JMP 24"           # 62: возврат в цикл C (проверка условия c < 100 будет на адресе 24)
]


# ===== ОТЛАДОЧНЫЙ ЗАПУСК =====

print("="*70)
print("ОТЛАДКА: ПОИСК ПИФАГОРОВЫХ ТРОЕК")
print("="*70)

# Создаем и запускаем процессор
debug_cpu = WorkingCPU()
debug_cpu.load_program(fixed_pythagoras)

# Запускаем с меньшим лимитом для отладки
print("\nЗапуск программы (первые 5000 шагов)...")
steps = debug_cpu.run(5000)

debug_cpu.print_state()

# Проверим, что c не превысило 100
if debug_cpu.RF[2] > 100:
    print(f"⚠ ВНИМАНИЕ: c = {debug_cpu.RF[2]} > 100! Условие цикла не работает.")
else:
    print(f"✓ c = {debug_cpu.RF[2]} <= 100, условие цикла работает.")

# Проверим найденные тройки
free_ptr = debug_cpu.mem[4]
if free_ptr > 5:
    print(f"\n✓ Найдены тройки! free_ptr = {free_ptr}")
    triple_count = (free_ptr - 5) // 3
    print(f"Найдено троек: {triple_count}")
    
    print("\nПервые найденные тройки:")
    for i in range(5, min(free_ptr, 20), 3):
        if i+2 < free_ptr:
            a, b, c = debug_cpu.mem[i], debug_cpu.mem[i+1], debug_cpu.mem[i+2]
            correct = (a*a + b*b == c*c)
            status = "✓" if correct else "✗"
            print(f"  ({a:2d}, {b:2d}, {c:2d}) {status}")
else:
    print(f"\nТройки еще не найдены. free_ptr = {free_ptr}")

# ===== ПРОВЕРКА УСЛОВИЯ c < 100 =====
print("\n" + "="*70)
print("ПРОВЕРКА УСЛОВИЯ c < 100")
print("="*70)

# Простой тест условия
test_condition = [
    # Загружаем тестовые значения
    "LTM 50, 0",    # c = 50 (должно быть < 100)
    "LTM 150, 1",   # c = 150 (должно быть >= 100)
    "LTM 100, 2",   # N = 100
    "LTM 1, 3",     # константа 1
    
    "MTR 0, 0",     # RF[0] = 50
    "MTR 1, 1",     # RF[1] = 150
    "MTR 9, 2",     # RF[9] = 100
    "MTR 8, 3",     # RF[8] = 1
    
    # Тест 1: c=50 < 100
    "LESS 0, 9, 10",   # RF[10] = (50 < 100) ? 1 : 0
    "JUMP_EQ 10, 8, 20", # если 1 == 1, прыгаем на успех
    
    # Не должно выполниться
    "LTM 0, 100",   # ошибка
    "JMP 25",
    
    # Успех (адрес 20)
    "LTM 1, 100",   # метка успеха 1
    
    # Тест 2: c=150 >= 100
    "LESS 1, 9, 10",   # RF[10] = (150 < 100) ? 0 : 0
    "JUMP_EQ 10, 8, 35", # если 0 == 1? Нет, не прыгаем
    
    # Должно выполниться (потому что не прыгнули)
    "LTM 2, 101",   # метка успеха 2
    "JMP 40",
    
    # Адрес 35 (не должно выполниться)
    "LTM 3, 102",   # ошибка
    
    # Конец
    "NOP"
]

test_cpu = WorkingCPU()
test_cpu.load_program(test_condition)
test_cpu.run(100)

print("\nРезультаты проверки условия:")
print(f"mem[100] = {test_cpu.mem[100]} (ожидается 1 для c=50 < 100)")
print(f"mem[101] = {test_cpu.mem[101]} (ожидается 2 для c=150 >= 100)")
print(f"mem[102] = {test_cpu.mem[102]} (ожидается 0 - не должно выполниться)")

if test_cpu.mem[100] == 1 and test_cpu.mem[101] == 2 and test_cpu.mem[102] == 0:
    print("✓ Условие c < 100 работает правильно!")
else:
    print("✗ Условие c < 100 работает некорректно")

# ===== ПОЛНЫЙ ЗАПУСК ПРОГРАММЫ =====
print("\n" + "="*70)
print("ПОЛНЫЙ ЗАПУСК ПРОГРАММЫ ПОИСКА ТРОЕК")
print("="*70)

# Запускаем полную программу с большим лимитом
full_cpu = WorkingCPU()
full_cpu.load_program(fixed_pythagoras)

print("\nЗапуск полной программы поиска троек...")
print("(Это может занять некоторое время)")
full_steps = full_cpu.run(200000)

print(f"\nПрограмма выполнена за {full_steps} шагов")
print(f"Конечный PC: {full_cpu.pc}")

# Результаты
free_ptr = full_cpu.mem[4]
if free_ptr > 5:
    triple_count = (free_ptr - 5) // 3
    print(f"\n✓ УСПЕХ: Найдено {triple_count} пифагоровых троек!")
    
    print("\nВсе найденные тройки:")
    all_correct = True
    
    for i in range(5, free_ptr, 3):
        if i+2 < free_ptr:
            a, b, c = full_cpu.mem[i], full_cpu.mem[i+1], full_cpu.mem[i+2]
            correct = (a*a + b*b == c*c)
            status = "✓" if correct else "✗"
            
            if not correct:
                all_correct = False
                
            print(f"  ({a:3d}, {b:3d}, {c:3d}) {status}")
    
    if all_correct:
        print(f"\n✓ Все {triple_count} троек корректны!")
    else:
        print(f"\n✗ Некоторые тройки некорректны")
        
    # Проверим известные тройки
    print(f"\nИзвестные тройки для c < 100 (должны быть найдены):")
    known_triples = [
        (3,4,5), (5,12,13), (6,8,10), (7,24,25), (8,15,17),
        (9,12,15), (9,40,41), (10,24,26), (11,60,61), (12,16,20),
        (12,35,37), (13,84,85), (14,48,50), (15,20,25), (15,36,39),
        (16,30,34), (18,24,30), (20,21,29), (21,28,35)
    ]
    
    found_count = 0
    for known in known_triples:
        found = False
        for i in range(5, free_ptr, 3):
            if i+2 < free_ptr:
                a, b, c = full_cpu.mem[i], full_cpu.mem[i+1], full_cpu.mem[i+2]
                if (a, b, c) == known:
                    found = True
                    break
        
        if found:
            print(f"  {known} ✓ найдена")
            found_count += 1
        else:
            print(f"  {known} ✗ не найдена")
    
    print(f"\nНайдено {found_count} из {len(known_triples)} известных троек")
    
else:
    print(f"\n✗ Тройки не найдены. free_ptr = {free_ptr}")

# ===== ДАННЫЕ ДЛЯ ОТЧЕТА =====
print("\n" + "="*70)
print("ДАННЫЕ ДЛЯ ОТЧЕТА (аналог Рисунка 2.2)")
print("="*70)
print(f"PC: {full_cpu.pc}")
print(f"Cur command: {full_cpu.program[full_cpu.pc].strip() if full_cpu.pc < len(full_cpu.program) else 'END'}")
print(f"Cycle Results: MEM[0:10] {full_cpu.mem[:10]}")
print(f"REGS: {full_cpu.RF[:10]}")

if free_ptr > 5:
    print(f"\nНайдено троек: {(free_ptr - 5) // 3}")
    print(f"Первые 3 тройки в памяти:")
    for i in range(5, min(free_ptr, 14), 3):
        if i+2 < free_ptr:
            a, b, c = full_cpu.mem[i], full_cpu.mem[i+1], full_cpu.mem[i+2]
            print(f"  MEM[{i}:{i+2}] = [{a}, {b}, {c}]")