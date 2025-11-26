import tkinter as tk
from tkinter import messagebox, ttk
import random
import sys

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра - Угадай число")
        self.root.geometry("550x450")
        self.root.minsize(450, 350)
        self.root.configure(bg='#2C3E50')
        
        #инициализация игровых переменных
        self.min_number = 1 
        self.max_number = 100
        self.max_attempts = 10
        self.secret_number = None
        self.attempts_left = None
        self.game_active = False
        self.score = 0
    
        self.setup_styles()
        self.create_widgets()
        self.new_game()
    
    def setup_styles(self):
        #настройка стилей для виджетов
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("Main.TFrame", background='#34495E')
        style.configure("Title.TLabel", font=("Arial", 18, "bold"), background='#34495E', foreground='white')
        style.configure("Info.TLabel", font=("Arial", 10), background='#34495E', foreground='#BDC3C7')
        style.configure("Attempts.TLabel", font=("Arial", 12, "bold"), foreground='#F39C12', background='#34495E')
        style.configure("Score.TLabel", font=("Arial", 11, "bold"), foreground='#2ECC71', background='#34495E')
        
        style.configure("Action.TButton", font=("Arial", 10, "bold"), background='#3498DB', foreground='white')
        style.map("Action.TButton", background=[('active', '#2980B9')])
        
        style.configure("Success.TButton", font=("Arial", 10, "bold"), background='#27AE60', foreground='white')
        style.map("Success.TButton", background=[('active', '#229954')])
        
        style.configure("Danger.TButton", font=("Arial", 10, "bold"), background='#E74C3C', foreground='white')
        style.map("Danger.TButton", background=[('active', '#C0392B')])
    
    def create_widgets(self):
        #создание основного интерфейса
        main_frame = ttk.Frame(self.root, style="Main.TFrame", padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        title_label = ttk.Label(main_frame, text="Угадай загаданное число", style="Title.TLabel")
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        range_info = ttk.Label(main_frame, 
                              text=f"Диапазон чисел: от {self.min_number} до {self.max_number}",
                              style="Info.TLabel")
        range_info.grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        self.score_label = ttk.Label(main_frame, text=f"Текущий счет: {self.score}", style="Score.TLabel")
        self.score_label.grid(row=2, column=0, columnspan=3, pady=(0, 15))
        
        input_frame = ttk.Frame(main_frame, style="Main.TFrame")
        input_frame.grid(row=3, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="Введите ваше число:", style="Info.TLabel").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.guess_entry = ttk.Entry(input_frame, font=("Arial", 14), width=15)
        self.guess_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 10))
        self.guess_entry.bind('<Return>', lambda event: self.check_guess())
        
        self.check_button = ttk.Button(input_frame, text="🔍 Проверить", command=self.check_guess, style="Action.TButton")
        self.check_button.grid(row=0, column=2, sticky=tk.W, pady=5)
        
        self.attempts_label = ttk.Label(main_frame, text="", style="Attempts.TLabel")
        self.attempts_label.grid(row=4, column=0, columnspan=3, pady=10)
        
        hint_frame = ttk.Frame(main_frame, style="Main.TFrame", relief='solid', borderwidth=1)
        hint_frame.grid(row=5, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        self.hint_label = ttk.Label(hint_frame, text="", style="Info.TLabel", font=("Arial", 11), 
                                   wraplength=400, justify='center')
        self.hint_label.pack(padx=10, pady=10)
    
        ttk.Label(main_frame, text="История ваших попыток:", style="Info.TLabel").grid(row=6, column=0, columnspan=3, sticky=tk.W, pady=(20, 5))
        
        list_frame = ttk.Frame(main_frame, style="Main.TFrame")
        list_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
       
        columns = ("attempt", "guess", "result")
        self.history_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=6)
       
        self.history_tree.heading("attempt", text="№ Попытки")
        self.history_tree.heading("guess", text="Ваше число")
        self.history_tree.heading("result", text="Результат")
        
        self.history_tree.column("attempt", width=90, anchor='center')
        self.history_tree.column("guess", width=90, anchor='center')
        self.history_tree.column("result", width=200, anchor='center')
       
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        control_frame = ttk.Frame(main_frame, style="Main.TFrame")
        control_frame.grid(row=8, column=0, columnspan=3, pady=15)
       
        new_game_button = ttk.Button(control_frame, text="Новая игра", command=self.new_game, style="Success.TButton")
        new_game_button.grid(row=0, column=0, padx=8)
        
        settings_button = ttk.Button(control_frame, text="Настройки", command=self.show_settings, style="Action.TButton")
        settings_button.grid(row=0, column=1, padx=8)
        
        rules_button = ttk.Button(control_frame, text="Правила", command=self.show_rules, style="Action.TButton")
        rules_button.grid(row=0, column=2, padx=8)
        
        exit_button = ttk.Button(control_frame, text="Выход", command=self.exit_game, style="Danger.TButton")
        exit_button.grid(row=0, column=3, padx=8)
    
    def new_game(self):
        #начало новой игры!!! (генерация числа и сброс состояния)
        try:
            #проверка валидности диапазона перед генерацией числа
            if self.min_number >= self.max_number:
                raise ValueError("Минимальное число должно быть меньше максимального")
            
            if self.max_attempts <= 0:
                raise ValueError("Количество попыток должно быть положительным числом")
                
            self.secret_number = random.randint(self.min_number, self.max_number)
            self.attempts_left = self.max_attempts
            self.game_active = True
        
            for item in self.history_tree.get_children():
                self.history_tree.delete(item)

            self.update_attempts_display()
            self.hint_label.config(text="Игра началась! Введите ваше число...")
            self.guess_entry.delete(0, tk.END)
            self.guess_entry.focus()
            
        except ValueError as e:
            messagebox.showerror("Ошибка настроек", f"{str(e)}\n\nПожалуйста, проверьте настройки игры.")
            self.game_active = False
        except Exception as e:
            self.handle_error(f"Ошибка при создании новой игры: {str(e)}")
    
    def check_guess(self):
        #проверка введенного пользователем числа
        if not self.game_active:
            return
            
        try:
            guess_text = self.guess_entry.get().strip()
            
            if not guess_text:
                messagebox.showwarning("Внимание", "Вы ничего не ввели! Пожалуйста, введите число.")
                return
                
            guess = int(guess_text)
        
            if guess < self.min_number or guess > self.max_number:
                messagebox.showwarning("Неверный диапазон", 
                                     f"Число должно быть от {self.min_number} до {self.max_number}\n"
                                     f"Вы ввели: {guess}")
                return
            
            if guess < 0 and self.min_number >= 0:
                messagebox.showwarning("Неверное число", 
                                     "В этой игре используются только положительные числа!")
                return
            
            
                
            
            #если все проверки пройдены, продолжаем игру
            self.attempts_left -= 1
            
            if guess == self.secret_number:
                self.game_won()
            elif guess < self.secret_number:
                self.add_to_history(guess, "Загаданное число БОЛЬШЕ")
                self.hint_label.config(text=f"Загаданное число БОЛЬШЕ вашего ({guess})")
            else:
                self.add_to_history(guess, "Загаданное число МЕНЬШЕ")
                self.hint_label.config(text=f"Загаданное число МЕНЬШЕ вашего ({guess})")
            
            if self.attempts_left <= 0 and self.game_active:
                self.game_lost()
    
            self.update_attempts_display()
            self.guess_entry.delete(0, tk.END)
            
        except ValueError as e:
            #обработка случая, когда пользователь ввел не число
            user_input = self.guess_entry.get()
        
            if user_input.isalpha():
                messagebox.showerror("Ошибка ввода", 
                                   f"Вы ввели текст '{user_input}'!\n"
                                   "Пожалуйста, введите целое число.")
            elif any(char in user_input for char in ['.', ',']):
                messagebox.showerror("Ошибка ввода", 
                                   "Я загадал целое число!\n"
                                   "Пожалуйста, введите целое число без запятых и точек.")
            else:
                messagebox.showerror("Ошибка ввода", 
                                   f"'{user_input}' - это не число!\n"
                                   "Пожалуйста, введите целое число.")
            
            self.add_to_history(user_input, "ОШИБКА: не число")
            
        except Exception as e:
            self.handle_error(f"Неожиданная ошибка при проверке числа: {str(e)}")
    
    def add_to_history(self, guess, result):
        attempt_number = self.max_attempts - self.attempts_left
        self.history_tree.insert("", tk.END, values=(attempt_number, guess, result))
        self.history_tree.see(self.history_tree.get_children()[-1])
    
    def update_attempts_display(self):
        self.attempts_label.config(text=f"Осталось попыток: {self.attempts_left}")
    
    def game_won(self):
        self.game_active = False
        attempt_number = self.max_attempts - self.attempts_left
        self.score += (self.attempts_left + 1) * 10  #начисление очков!
        self.add_to_history(self.secret_number, "ПОБЕДА! Вы угадали число!")
        self.hint_label.config(text=f"Поздравляем! Вы угадали число за {attempt_number} попыток!")
        self.score_label.config(text=f"Текущий счет: {self.score}")
        messagebox.showinfo("Победа!", 
                          f"Поздравляем!\n\nВы угадали число {self.secret_number} за {attempt_number} попыток!\n\n+{(self.attempts_left + 1) * 10} очков!")
    
    def game_lost(self):
        self.game_active = False
        self.add_to_history("", "ПРОИГРЫШ! Попытки закончились")
        self.hint_label.config(text=f"К сожалению, попытки закончились. Загаданное число: {self.secret_number}")
        messagebox.showinfo("Игра окончена", 
                          f"К сожалению, попытки закончились.\n\nЗагаданное число: {self.secret_number}\n\nПопробуйте ещё раз!")
    
    def show_settings(self):
        #окно настроек игры
        try:
            settings_window = tk.Toplevel(self.root)
            settings_window.title("Настройки игры")
            settings_window.geometry("350x250")
            settings_window.resizable(False, False)
            settings_window.configure(bg='#2C3E50')
            settings_window.transient(self.root)
            settings_window.grab_set()
    
            settings_frame = ttk.Frame(settings_window, style="Main.TFrame", padding="15")
            settings_frame.pack(fill=tk.BOTH, expand=True)
            
            ttk.Label(settings_frame, text="Минимальное число:", style="Info.TLabel").grid(row=0, column=0, sticky=tk.W, pady=8)
            min_var = tk.StringVar(value=str(self.min_number))
            min_entry = ttk.Entry(settings_frame, textvariable=min_var, width=12, font=("Arial", 10))
            min_entry.grid(row=0, column=1, pady=8, padx=5)
            
            ttk.Label(settings_frame, text="Максимальное число:", style="Info.TLabel").grid(row=1, column=0, sticky=tk.W, pady=8)
            max_var = tk.StringVar(value=str(self.max_number))
            max_entry = ttk.Entry(settings_frame, textvariable=max_var, width=12, font=("Arial", 10))
            max_entry.grid(row=1, column=1, pady=8, padx=5)
        
            ttk.Label(settings_frame, text="Количество попыток:", style="Info.TLabel").grid(row=2, column=0, sticky=tk.W, pady=8)
            attempts_var = tk.StringVar(value=str(self.max_attempts))
            attempts_entry = ttk.Entry(settings_frame, textvariable=attempts_var, width=12, font=("Arial", 10))
            attempts_entry.grid(row=2, column=1, pady=8, padx=5)
            
            button_frame = ttk.Frame(settings_frame, style="Main.TFrame")
            button_frame.grid(row=3, column=0, columnspan=2, pady=20)
            
            def apply_settings():
                try:
                    new_min = min_var.get()
                    new_max = max_var.get()
                    new_attempts = attempts_var.get()
                
                    if not new_min or not new_max or not new_attempts:
                        raise ValueError("Все поля должны быть заполнены!")
                    
                    new_min = int(new_min)
                    new_max = int(new_max)
                    new_attempts = int(new_attempts)
                    
                    #логика
                    if new_min >= new_max:
                        raise ValueError("Минимальное число должно быть меньше максимального")
                    
                    if new_attempts <= 0:
                        raise ValueError("Количество попыток должно быть положительным числом")
                    
                    if new_min < 0:
                        raise ValueError("Минимальное число не может быть отрицательным")
                    
                    if new_max > 1000:
                        raise ValueError("Слишком большой диапазон! Максимум 1000")
                        
                    self.min_number = new_min
                    self.max_number = new_max
                    self.max_attempts = new_attempts
                    
                    settings_window.destroy()
                    self.new_game()
                    
                except ValueError as e:
                    error_message = str(e)
                    
                    if "invalid literal" in error_message:
                        messagebox.showerror("Ошибка", "Пожалуйста, введите корректные числовые значения!")
                    else:
                        messagebox.showerror("Ошибка", f"{error_message}")
                        
                except Exception as e:
                    self.handle_error(f"Неожиданная ошибка в настройках: {str(e)}")
            
            ttk.Button(button_frame, text="Применить", command=apply_settings, style="Success.TButton").grid(row=0, column=0, padx=8)
            ttk.Button(button_frame, text="Отмена", command=settings_window.destroy, style="Danger.TButton").grid(row=0, column=1, padx=8)
            
        except Exception as e:
            self.handle_error(f"Ошибка при открытии настроек: {str(e)}")
    
    def show_rules(self):
        rules_text = """
ПРАВИЛА ИГРЫ:

• Компьютер загадывает случайное число в выбранном диапазоне
• Ваша задача - угадать это число за ограниченное количество попыток
• После каждой попытки вы получаете подсказку:
  - БОЛЬШЕ - если загаданное число больше вашего
  - МЕНЬШЕ - если загаданное число меньше вашего
• Выигрыш приносит очки в зависимости от оставшихся попыток
• Чем быстрее угадаете - тем больше очков получите!

Успехов! 
        """
        messagebox.showinfo("Правила игры", rules_text)
    
    def exit_game(self):
        if messagebox.askyesno("Выход", "Вы уверены, что хотите выйти из игры?"):
            self.root.quit()
    
    def handle_error(self, error_message):
        print(f"Ошибка: {error_message}")
        messagebox.showerror("Ошибка", 
                           f"Произошла ошибка:\n{error_message}\n\nПрограмма продолжит работу.")

def main():
    try:
        root = tk.Tk()
        app = NumberGuessingGame(root)
        root.mainloop()
    except Exception as e:
        print(f"Критическая ошибка: {e}")
        messagebox.showerror("Ошибка", f"Не удалось запустить приложение: {e}")

if __name__ == "__main__":
    main()