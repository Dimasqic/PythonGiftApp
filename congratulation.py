import tkinter as tk

# from tkinter import messagebox  <-- Эту строку мы больше не используем

# --- CONFIGURATION SECTION ---
app_title = "Специальное сообщение"
window_size = "500x350"
background_color = '#ffe4e1'
text_color_main = '#d02090'
text_color_secondary = '#333'
button_bg = '#ff69b4'

main_message = "Ты — (поздравление),\n(поздравление)\n🤍"


# --- END OF CONFIGURATION ---


def show_custom_gift_window():
    """Создает и показывает кастомное окно подарка."""

    # Создаем новое окно, которое появляется сверху
    gift_window = tk.Toplevel(root)
    gift_window.title("Подарок")
    gift_window.geometry("500x150")
    gift_window.configure(bg=background_color)

    # Текст внутри нового окна
    label_gift = tk.Label(gift_window,
                          text="(Секретный подарок XXXXXXXXXXXXXXXX) 🎁",
                          font=("Arial", 12, "bold"),
                          bg=background_color,
                          fg=text_color_secondary)
    label_gift.pack(pady=20)

    # Кнопка закрытия внутри нового окна
    # Теперь текст кнопки - кастомный
    btn_close = tk.Button(gift_window,
                          text="Повернись, чтобы забрать подарок!",
                          command=gift_window.destroy,  # Эта команда закрывает только это окно
                          bg=button_bg,
                          fg='white')
    btn_close.pack(pady=10)


# Создание главного окна приложения (старый код)
root = tk.Tk()
root.configure(bg=background_color)
root.title(app_title)
root.geometry(window_size)
root.configure(bg=background_color)

# ... (Остальной код интерфейса не менялся) ...
label_hello = tk.Label(root, text="Димас подготовил сюрприз!", font=("Arial", 14, "bold"), bg=background_color,
                       fg=text_color_secondary)
label_hello.pack(pady=20)

label_main = tk.Label(root, text=main_message, font=("Times New Roman", 18, "italic"), bg=background_color,
                      fg=text_color_main)
label_main.pack(pady=30)

# Кнопка в главном окне
btn = tk.Button(root,
                text="Нажми, чтобы получить подарок",
                command=show_custom_gift_window,  # Теперь она вызывает новую функцию
                bg=button_bg,
                fg='white',
                font=("Arial", 10, "bold"),
                relief="raised",
                bd=5)
btn.pack(pady=20)

# Запуск цикла обработки событий окна
if __name__ == "__main__":
    root.mainloop()
    if __name__ == "__main__":
        root = tk.Tk()
        root.title(app_title)
        root.geometry(window_size)
        root.configure(bg=background_color)

        label_hello = tk.Label(root, text="Димас подготовил сюрприз!", font=("Arial", 14, "bold"),
                               bg=background_color, fg=text_color_secondary)
        label_hello.pack(pady=20)

        label_main = tk.Label(root, text=main_message, font=("Times New Roman", 18, "italic"),
                              bg=background_color, fg=text_color_main)
        label_main.pack(pady=30)

        btn = tk.Button(root, text="Нажми, чтобы получить подарок",
                        command=show_custom_gift_window,
                        bg=button_bg, fg='white', font=("Arial", 10, "bold"),
                        relief="raised", bd=5)
        btn.pack(pady=20)

        root.mainloop()