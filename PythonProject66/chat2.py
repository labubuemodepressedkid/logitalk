import customtkinter as ctk

window = ctk.CTk()
window.geometry("450x400")
window.title("Mini Telegram")

messages = {}
message_id_counter = 0
editing_id = None  # ID повідомлення, яке редагується

# Поле для вводу тексту
entry = ctk.CTkEntry(window, width=300)
entry.pack(pady=10)

# Фрейм для чату
chat_frame = ctk.CTkScrollableFrame(window, width=420, height=300)
chat_frame.pack()

# Кнопка (спочатку "Відправити")
send_btn = ctk.CTkButton(window, text="Відправити", fg_color="blue", text_color="white", font=("Arial", 14, "bold"))
send_btn.pack(pady=5)


def refresh_chat():
    for widget in chat_frame.winfo_children():
        widget.destroy()

    for msg_id, text in messages.items():
        msg_frame = ctk.CTkFrame(chat_frame)
        msg_frame.pack(fill="x", pady=2)

        msg_label = ctk.CTkLabel(msg_frame, text=text, anchor="w")
        msg_label.pack(side="left", padx=5, pady=5, fill="x", expand=True)

        edit_btn = ctk.CTkButton(msg_frame, text="✏", width=30, command=lambda i=msg_id: edit_message(i))
        delete_btn = ctk.CTkButton(msg_frame, text="🗑", width=30, command=lambda i=msg_id: delete_message(i))

        # кнопки розташовуємо, але ховаємо
        edit_btn.pack(side="right", padx=2)
        delete_btn.pack(side="right", padx=2)
        edit_btn.pack_forget()
        delete_btn.pack_forget()

        def show_buttons(event):
            edit_btn.pack(side="right", padx=2)
            delete_btn.pack(side="right", padx=2)

        def hide_buttons(event):
            if not (event.widget == edit_btn or event.widget == delete_btn):
                edit_btn.pack_forget()
                delete_btn.pack_forget()

        for w in (msg_frame, msg_label, edit_btn, delete_btn):
            w.bind("<Enter>", show_buttons)
            w.bind("<Leave>", hide_buttons)


def send_message():
    global message_id_counter, editing_id
    text = entry.get()
    if text.strip():
        if editing_id is not None:
            # зберігаємо відредаговане
            messages[editing_id] = text
            editing_id = None
            send_btn.configure(text="Відправити", font=("Arial", 14, "bold"))
        else:
            # додаємо нове повідомлення
            messages[message_id_counter] = text
            message_id_counter += 1
        entry.delete(0, "end")
        refresh_chat()


def edit_message(msg_id):
    global editing_id
    editing_id = msg_id
    entry.delete(0, "end")
    entry.insert(0, messages[msg_id])  # вставляємо старий текст
    send_btn.configure(text="Зберегти ✅", fg_color="green", font=("Comic Sans MS", 14, "bold"))


def delete_message(msg_id):
    global editing_id
    if editing_id == msg_id:
        editing_id = None
        send_btn.configure(text="Відправити", font=("Arial", 14, "bold"))
        entry.delete(0, "end")
    del messages[msg_id]
    refresh_chat()


# Прив'язуємо кнопку
send_btn.configure(command=send_message)

window.mainloop()
