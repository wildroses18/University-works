# ===== Эмулятор процессора Pennywise610 (адаптированный) =====
# Реализует систему команд из Таблицы 2.1 и цикл выполнения из Таблицы 2.4

class CPU_Emulator:
    def __init__(self):
        # Размерности согласно Таблицам 2.2 и 2.3
        self.CMD_SIZE = 24
        self.CMD_MEM_SIZE = 256
        self.DATA_MEM_SIZE = 1024
        self.RF_SIZE = 16
        self.OPCODE_BITS = 4
        self.LIT_BITS = 10
        self.ADR_M_BITS = 10
        self.ADR_R_BITS = 4

        # Ресурсы процессора (Таблица 2.3)
        self.cmd_mem = [0] * self.CMD_MEM_SIZE  # Память команд
        self.mem = [0] * self.DATA_MEM_SIZE     # Память данных
        self.RF = [0] * self.RF_SIZE            # Регистровый файл
        self.pc = 0                             # Счётчик команд
        self.cmd_reg = 0                        # Регистр команды
        self.stage_counter = 0                  # Счётчик тактов (0-4)
        self.op1 = 0
        self.op2 = 0
        self.res = 0

        # Коды операций (OpCode)
        self.OPCODES = {
            'NOP': 0,
            'LTM': 1,
            'MTR': 2,
            'RTR': 3,
            'RTM': 4,
            'SUM': 5,
            'MUL': 6,
            'LESS': 7,
            'JUMP_EQ': 8,
            'JMP': 9
        }
        self.OPCODES_REV = {v: k for k, v in self.OPCODES.items()}

        # Флаги для отладки
        self.verbose = False
        self.max_cycles = 1000000  # Защита от бесконечного цикла

    def load_program(self, program_lines):
        """Загружает текстовую программу в память команд"""
        addr = 0
        for line in program_lines:
            line = line.strip()
            if not line or line.startswith(';'):
                continue  # Пропускаем пустые строки и комментарии

            # Упрощённый парсинг: команда и аргументы
            parts = line.split()
            cmd = parts[0]
            args = [int(x.rstrip(',')) for x in parts[1:]] if len(parts) > 1 else []

            # Кодируем команду в 24-битное слово
            encoded = self.encode_instruction(cmd, args)
            if encoded is not None:
                self.cmd_mem[addr] = encoded
                if self.verbose:
                    print(f"cmd_mem[{addr}] = {encoded:024b} ({self.OPCODES_REV[encoded >> 20]})")
                addr += 1
            else:
                print(f"Ошибка кодирования: {line}")

    def encode_instruction(self, cmd, args):
        """Кодирует команду в 24-битное слово (упрощённо)"""
        if cmd not in self.OPCODES:
            return None

        opcode = self.OPCODES[cmd]
        encoded = opcode << 20

        if cmd == 'NOP':
            return encoded
        elif cmd == 'LTM':
            # Формат: [OpCode][literal(10)][adr_m(10)]
            if len(args) == 2:
                literal, adr_m = args
                encoded |= (literal & 0x3FF) << 10
                encoded |= (adr_m & 0x3FF)
            return encoded
        elif cmd == 'MTR':
            # Формат: [OpCode][adr_r1(4)+0(6)][adr_m(10)]
            if len(args) == 2:
                adr_r1, adr_m = args
                encoded |= (adr_r1 & 0xF) << 16
                encoded |= (adr_m & 0x3FF)
            return encoded
        elif cmd == 'RTR':
            # Формат: [OpCode][adr_r1(4)+adr_r2(4)+0(2)][0(10)]
            if len(args) == 2:
                adr_r1, adr_r2 = args
                encoded |= (adr_r1 & 0xF) << 16
                encoded |= (adr_r2 & 0xF) << 12
            return encoded
        elif cmd == 'RTM':
            # Формат: [OpCode][adr_r1(4)+0(6)][adr_m(10)]
            if len(args) == 2:
                adr_r1, adr_m = args
                encoded |= (adr_r1 & 0xF) << 16
                encoded |= (adr_m & 0x3FF)
            return encoded
        elif cmd in ['SUM', 'MUL', 'LESS']:
            # Формат: [OpCode][adr_r1(4)+adr_r2(4)+adr_r3(4)+0(2)][0(10)]
            if len(args) == 3:
                adr_r1, adr_r2, adr_r3 = args
                encoded |= (adr_r1 & 0xF) << 16
                encoded |= (adr_r2 & 0xF) << 12
                encoded |= (adr_r3 & 0xF) << 8
            return encoded
        elif cmd == 'JUMP_EQ':
            # Формат: [OpCode][adr_r1(4)+adr_r2(4)+0(2)][adr_to_jump(10)]
            if len(args) == 3:
                adr_r1, adr_r2, adr_to_jump = args
                encoded |= (adr_r1 & 0xF) << 16
                encoded |= (adr_r2 & 0xF) << 12
                encoded |= (adr_to_jump & 0x3FF)
            return encoded
        elif cmd == 'JMP':
            # Формат: [OpCode][adr_to_jump(10)][0(10)]
            if len(args) == 1:
                adr_to_jump = args[0]
                encoded |= (adr_to_jump & 0x3FF) << 10
            return encoded
        return None

    def decode_instruction(self, cmd_word):
        """Декодирует 24-битную команду"""
        opcode = (cmd_word >> 20) & 0xF
        field_x = (cmd_word >> 10) & 0x3FF  # Бит 19:10
        field_y = cmd_word & 0x3FF         # Бит 9:0

        cmd_name = self.OPCODES_REV.get(opcode, 'UNKNOWN')

        # Извлекаем поля в зависимости от команды
        if cmd_name == 'LTM':
            literal = field_x
            adr_m = field_y
            return cmd_name, {'literal': literal, 'adr_m': adr_m}
        elif cmd_name in ['MTR', 'RTM']:
            adr_r1 = (field_x >> 6) & 0xF
            adr_m = field_y
            return cmd_name, {'adr_r1': adr_r1, 'adr_m': adr_m}
        elif cmd_name == 'RTR':
            adr_r1 = (field_x >> 6) & 0xF
            adr_r2 = (field_x >> 2) & 0xF
            return cmd_name, {'adr_r1': adr_r1, 'adr_r2': adr_r2}
        elif cmd_name in ['SUM', 'MUL', 'LESS']:
            adr_r1 = (field_x >> 6) & 0xF
            adr_r2 = (field_x >> 2) & 0xF
            adr_r3 = (field_x << 2) & 0xF  # Упрощённо
            return cmd_name, {'adr_r1': adr_r1, 'adr_r2': adr_r2, 'adr_r3': adr_r3}
        elif cmd_name == 'JUMP_EQ':
            adr_r1 = (field_x >> 6) & 0xF
            adr_r2 = (field_x >> 2) & 0xF
            adr_to_jump = field_y
            return cmd_name, {'adr_r1': adr_r1, 'adr_r2': adr_r2, 'adr_to_jump': adr_to_jump}
        elif cmd_name == 'JMP':
            adr_to_jump = field_x
            return cmd_name, {'adr_to_jump': adr_to_jump}
        else:  # NOP и другие
            return cmd_name, {}

    def execute_cycle(self):
        """Выполняет один 5-тактный цикл для текущей команды"""
        cycle = self.stage_counter

        if cycle == 0:  # FETCH
            self.cmd_reg = self.cmd_mem[self.pc]
            if self.verbose:
                cmd_name, _ = self.decode_instruction(self.cmd_reg)
                print(f"FETCH: pc={self.pc}, cmd={cmd_name}")

        elif cycle == 1:  # DECODE / Op1
            cmd_name, fields = self.decode_instruction(self.cmd_reg)
            if cmd_name == 'LTM':
                self.op1 = fields.get('literal', 0)
            elif cmd_name in ['MTR', 'RTR', 'RTM', 'SUM', 'MUL', 'LESS', 'JUMP_EQ']:
                adr_r1 = fields.get('adr_r1', 0)
                self.op1 = self.RF[adr_r1]
            elif cmd_name == 'JMP':
                self.op1 = fields.get('adr_to_jump', 0)

        elif cycle == 2:  # Op2
            cmd_name, fields = self.decode_instruction(self.cmd_reg)
            if cmd_name in ['SUM', 'MUL', 'LESS', 'JUMP_EQ']:
                adr_r2 = fields.get('adr_r2', 0)
                self.op2 = self.RF[adr_r2]

        elif cycle == 3:  # EXECUTE
            cmd_name, fields = self.decode_instruction(self.cmd_reg)
            if cmd_name in ['LTM', 'MTR', 'RTR', 'RTM', 'JMP']:
                self.res = self.op1
            elif cmd_name == 'SUM':
                self.res = self.op1 + self.op2
            elif cmd_name == 'MUL':
                self.res = self.op1 * self.op2
            elif cmd_name == 'LESS':
                self.res = 1 if self.op1 < self.op2 else 0
            elif cmd_name == 'JUMP_EQ':
                self.res = 1 if self.op1 == self.op2 else 0

        elif cycle == 4:  # WRITEBACK
            cmd_name, fields = self.decode_instruction(self.cmd_reg)
            if cmd_name == 'LTM':
                adr_m = fields.get('adr_m', 0)
                self.mem[adr_m] = self.res
                self.pc += 1
            elif cmd_name == 'MTR':
                adr_r1 = fields.get('adr_r1', 0)
                self.RF[adr_r1] = self.res
                self.pc += 1
            elif cmd_name == 'RTR':
                adr_r1 = fields.get('adr_r1', 0)
                self.RF[adr_r1] = self.res
                self.pc += 1
            elif cmd_name == 'RTM':
                adr_m = fields.get('adr_m', 0)
                self.mem[adr_m] = self.res
                self.pc += 1
            elif cmd_name in ['SUM', 'MUL', 'LESS']:
                adr_r3 = fields.get('adr_r3', 0)
                self.RF[adr_r3] = self.res
                self.pc += 1
            elif cmd_name == 'JUMP_EQ':
                if self.res == 1:  # Условие истинно
                    adr_to_jump = fields.get('adr_to_jump', 0)
                    self.pc = adr_to_jump
                else:
                    self.pc += 1
            elif cmd_name == 'JMP':
                self.pc = self.res
            elif cmd_name == 'NOP':
                self.pc += 1
            else:
                self.pc += 1  # На всякий случай

            # Сбрасываем промежуточные регистры
            self.op1 = self.op2 = self.res = 0

        # Увеличиваем счётчик тактов (0→1→2→3→4→0)
        self.stage_counter = (cycle + 1) % 5

    def run(self, max_cycles=None):
        """Запускает выполнение программы"""
        if max_cycles is None:
            max_cycles = self.max_cycles

        cycles = 0
        while cycles < max_cycles:
            # Если мы в такте 0 и команда NOP по адресу FINISH - считаем завершением
            if self.stage_counter == 0:
                cmd = self.cmd_mem[self.pc]
                cmd_name, _ = self.decode_instruction(cmd)
                if cmd_name == 'NOP' and self.pc >= 60:  # Адрес FINISH
                    print(f"Программа завершена. Исполнено циклов: {cycles}")
                    break

            self.execute_cycle()
            cycles += 1

        if cycles >= max_cycles:
            print(f"Достигнут максимум циклов ({max_cycles})")

    def print_memory(self, start=0, end=100):
        """Выводит состояние памяти"""
        print("\n" + "="*60)
        print("СОСТОЯНИЕ ПАМЯТИ ПОСЛЕ ВЫПОЛНЕНИЯ ПРОГРАММЫ")
        print("="*60)
        for i in range(start, min(end, len(self.mem))):
            if self.mem[i] != 0 or i < 10:
                print(f"MEM[{i:3d}] = {self.mem[i]:5d}", end="  ")
                if (i - start + 1) % 5 == 0:
                    print()
        print("\n" + "="*60)

    def print_results(self):
        """Выводит найденные пифагоровы тройки"""
        free_ptr = self.mem[4]
        if free_ptr <= 5:
            print("Тройки не найдены.")
            return

        print(f"\nНайденные пифагоровы тройки (c < 100):")
        print(f"free_ptr = {free_ptr}, значит троек: {(free_ptr - 5) // 3}")
        print("-"*40)

        i = 5
        triple_num = 1
        while i + 2 < free_ptr:
            a = self.mem[i]
            b = self.mem[i+1]
            c = self.mem[i+2]
            print(f"Тройка #{triple_num:2d}: ({a:2d}, {b:2d}, {c:2d})", end="")
            # Проверка корректности
            if a*a + b*b == c*c:
                print("  ✓")
            else:
                print("  ✗ ОШИБКА!")
            i += 3
            triple_num += 1


# ===== ПРОГРАММА ДЛЯ ТЕСТИРОВАНИЯ =====
if __name__ == "__main__":
    # Текст программы (исправленная версия)
    program = """
    ; === ИНИЦИАЛИЗАЦИЯ ===
    LTM 100, 0       ; mem[0] = N = 100
    LTM 1, 1         ; mem[1] = a = 1
    LTM 1, 2         ; mem[2] = b = 1
    LTM 1, 3         ; mem[3] = c = 1
    LTM 5, 4         ; mem[4] = free_ptr = 5

    ; Загружаем константы в регистры
    LTM 1, 100       ; mem[100] = 1
    LTM 100, 101     ; mem[101] = 100
    MTR 8, 100       ; RF[8] = 1
    MTR 9, 101       ; RF[9] = 100

    ; Инициализация a
    MTR 0, 1         ; RF[0] = a

    ; === ВНЕШНИЙ ЦИКЛ ПО A ===
    LOOP_A:
        ; b = a
        RTR 1, 0      ; RF[1] = a
        RTM 1, 2      ; mem[2] = b

        ; === ВНУТРЕННИЙ ЦИКЛ ПО B ===
        LOOP_B:
            ; b = b + 1
            SUM 1, 8, 1 ; b++
            RTM 1, 2    ; mem[2] = b

            ; Проверка b < N
            LESS 1, 9, 10 ; RF[10] = (b < N) ? 1 : 0
            JUMP_EQ 10, 8, CONTINUE_B ; if (b < N) -> CONTINUE_B
            JMP END_LOOP_B
        CONTINUE_B:

            ; Вычисляем a² и b²
            MUL 0, 0, 3 ; RF[3] = a²
            MUL 1, 1, 4 ; RF[4] = b²
            SUM 3, 4, 6 ; RF[6] = a² + b²

            ; c = b + 1
            SUM 1, 8, 2 ; c = b + 1
            RTM 2, 3    ; mem[3] = c

            ; === ВНУТРЕННИЙ ЦИКЛ ПО C ===
            LOOP_C:
                ; Проверка c < N
                LESS 2, 9, 10 ; RF[10] = (c < N) ? 1 : 0
                JUMP_EQ 10, 8, CONTINUE_C ; if (c < N) -> CONTINUE_C
                JMP END_LOOP_C
            CONTINUE_C:

                ; Вычисляем c²
                MUL 2, 2, 5 ; RF[5] = c²

                ; Проверка a² + b² == c²
                JUMP_EQ 6, 5, FOUND_TRIPLE

                ; c = c + 1
                SUM 2, 8, 2 ; c++
                RTM 2, 3
                JMP LOOP_C
            END_LOOP_C:

            JMP LOOP_B
        END_LOOP_B:

        ; a = a + 1
        SUM 0, 8, 0 ; a++
        RTM 0, 1

        ; Проверка a < N
        LESS 0, 9, 10 ; RF[10] = (a < N) ? 1 : 0
        JUMP_EQ 10, 8, LOOP_A

    ; Программа завершила перебор
    FINISH:
        NOP
        JMP FINISH

    ; === ПОДПРОГРАММА СОХРАНЕНИЯ ТРОЙКИ ===
    FOUND_TRIPLE:
        ; Загружаем текущий free_ptr
        MTR 10, 4      ; RF[10] = mem[4]

        ; Сохраняем a, b, c
        RTM 0, 10      ; mem[free_ptr] = a
        SUM 10, 8, 10  ; free_ptr++
        RTM 1, 10      ; mem[free_ptr] = b
        SUM 10, 8, 10  ; free_ptr++
        RTM 2, 10      ; mem[free_ptr] = c
        SUM 10, 8, 10  ; free_ptr++

        ; Сохраняем обновлённый free_ptr
        RTM 10, 4      ; mem[4] = free_ptr

        ; Продолжаем цикл
        SUM 2, 8, 2    ; c++
        RTM 2, 3
        JMP LOOP_C
    """.split('\n')

    # Создаём и настраиваем эмулятор
    cpu = CPU_Emulator()
    # cpu.verbose = True  # Раскомментировать для подробного вывода

    # Загружаем программу
    cpu.load_program(program)

    # Запускаем выполнение
    print("Запуск эмулятора процессора...")
    cpu.run(max_cycles=2000000)  # Увеличил лимит для полного выполнения

    # Выводим результаты
    cpu.print_memory(0, 60)
    cpu.print_results()

    # Дополнительная информация
    print(f"\nКонечное состояние регистров:")
    for i in range(16):
        if cpu.RF[i] != 0 or i < 10:
            print(f"RF[{i}] = {cpu.RF[i]}", end="  ")
    print()