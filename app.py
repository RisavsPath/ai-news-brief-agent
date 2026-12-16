import tkinter as tk
from queue import Empty, Queue
from threading import Thread
from tkinter import ttk

from brief_agent import (
    BriefError,
    create_brief,
    load_config,
    play_mp3,
    require_gemini,
    save_mp3,
    send_telegram,
    telegram_configured,
)


def main():
    config = load_config()
    root = tk.Tk()
    root.title("AI News Brief Agent")
    root.geometry("760x540")
    root.minsize(550, 400)
    root.configure(bg="#171b24")

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", background="#171b24", foreground="#edf2f7", font=("Segoe UI", 11))
    style.configure("Title.TLabel", font=("Segoe UI Semibold", 23))
    style.configure("Status.TLabel", foreground="#acbbcc")
    style.configure("TEntry", fieldbackground="#242b38", foreground="#edf2f7", insertcolor="#edf2f7")
    style.map("TEntry", fieldbackground=[("disabled", "#1d222d")])
    style.configure("TRadiobutton", indicatorbackground="#242b38")
    style.map("TRadiobutton", background=[("active", "#242b38")],
              indicatorbackground=[("selected", "#79dbc5")])
    style.configure("TButton", background="#303a4a", padding=(12, 7))
    style.map("TButton", background=[("active", "#435166")], foreground=[("disabled", "#a2acbb")])
    style.configure("Accent.TButton", background="#79dbc5", foreground="#122423")
    style.map("Accent.TButton", background=[("disabled", "#303a4a"), ("active", "#a1eddd")],
              foreground=[("disabled", "#a2acbb")])

    frame = ttk.Frame(root, padding=24)
    frame.pack(expand=True, fill="both")
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(4, weight=1)
    ttk.Label(frame, text="AI News Brief Agent", style="Title.TLabel").grid(row=0, sticky="w")

    source = tk.StringVar(value="web")
    url = tk.StringVar()
    status = tk.StringVar()
    brief = ""
    busy = False
    telegram_ready = telegram_configured(config)
    results = Queue()

    choices = ttk.Frame(frame)
    choices.grid(row=1, sticky="w", pady=(16, 6))
    web_choice = ttk.Radiobutton(choices, text="Web page", variable=source, value="web")
    daily_choice = ttk.Radiobutton(choices, text="Daily news", variable=source, value="daily")
    web_choice.pack(side="left", padx=(0, 14))
    daily_choice.pack(side="left")

    url_row = ttk.Frame(frame)
    url_row.grid(row=2, sticky="ew")
    url_row.columnconfigure(1, weight=1)
    ttk.Label(url_row, text="URL").grid(row=0, column=0, padx=(0, 10))
    url_entry = ttk.Entry(url_row, textvariable=url)
    url_entry.grid(row=0, column=1, sticky="ew", ipady=4)

    ttk.Label(frame, text="Brief").grid(row=3, sticky="w", pady=(14, 4))
    output = ttk.Frame(frame)
    output.grid(row=4, sticky="nsew")
    output.rowconfigure(0, weight=1)
    output.columnconfigure(0, weight=1)
    text = tk.Text(
        output, wrap="word", state="disabled", font=("Segoe UI", 12),
        bg="#242b38", fg="#edf2f7", selectbackground="#3e655f",
        relief="flat", padx=14, pady=12, highlightthickness=0,
    )
    scroll = ttk.Scrollbar(output, orient="vertical", command=text.yview)
    text.configure(yscrollcommand=scroll.set)
    text.grid(row=0, column=0, sticky="nsew")
    scroll.grid(row=0, column=1, sticky="ns")

    actions = ttk.Frame(frame)
    actions.grid(row=5, sticky="ew", pady=(14, 8))
    ttk.Label(frame, textvariable=status, style="Status.TLabel").grid(row=6, sticky="w")

    def update_controls():
        url_entry.configure(state="normal" if source.get() == "web" and not busy else "disabled")
        state = "disabled" if busy else "normal"
        web_choice.configure(state=state)
        daily_choice.configure(state=state)
        create_button.configure(state=state)
        play_button.configure(state="normal" if brief and not busy else "disabled")
        send_button.configure(state="normal" if brief and telegram_ready and not busy else "disabled")

    def show_brief(value):
        nonlocal brief
        brief = value
        text.configure(state="normal")
        text.delete("1.0", "end")
        text.insert("1.0", brief)
        text.configure(state="disabled")

    def start_work(action, work, progress):
        nonlocal busy
        busy = True
        status.set(progress)
        update_controls()

        def worker():
            try:
                value = work()
            except BriefError as error:
                results.put((action, None, str(error)))
            except Exception:
                results.put((action, None, "Something went wrong while processing the brief."))
            else:
                results.put((action, value, None))

        Thread(target=worker, daemon=True).start()
        root.after(50, check_result)

    def check_result():
        nonlocal busy
        try:
            action, value, error = results.get_nowait()
        except Empty:
            root.after(50, check_result)
            return
        busy = False
        if error:
            status.set(error)
        elif action == "create":
            show_brief(value)
            status.set("Brief ready.")
        elif action == "play":
            try:
                play_mp3(value)
            except BriefError as play_error:
                status.set(str(play_error))
            else:
                status.set("Opened the MP3 in your default player.")
        else:
            status.set("Brief sent to Telegram.")
        update_controls()

    def create():
        address = url.get() if source.get() == "web" else None
        show_brief("")
        start_work("create", lambda: create_brief(config, address), "Creating brief…")

    def play():
        current_brief = brief
        start_work("play", lambda: save_mp3(current_brief), "Creating MP3…")

    def send():
        current_brief = brief
        start_work("send", lambda: send_telegram(current_brief, config), "Sending to Telegram…")

    create_button = ttk.Button(actions, text="Create brief", style="Accent.TButton", command=create)
    play_button = ttk.Button(actions, text="Play", command=play)
    send_button = ttk.Button(actions, text="Send to Telegram", command=send)
    for button in (create_button, play_button, send_button):
        button.pack(side="left", padx=(0, 8))

    web_choice.configure(command=update_controls)
    daily_choice.configure(command=update_controls)
    update_controls()
    url_entry.focus_set()
    try:
        require_gemini(config)
    except BriefError as error:
        status.set(str(error))
    root.mainloop()


if __name__ == "__main__":
    main()
