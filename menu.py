from customtkinter import *
from PIL import Image, ImageTk


class ConnectWindow(CTk):
    def __init__(self):
        super().__init__()

        self.name = None
        self.host = None
        self.port = None
        self.geometry("400x500")
        self.title("Launcher")

        self.canvas = CTkCanvas(self, width=400, height=500)
        self.canvas.pack(fill="both", expand=True)

        self.bg_image = Image.open("asset_level/background3.jpg")
        self.bg_image = self.bg_image.resize((400, 500))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.frame = CTkFrame(self.canvas, fg_color="transparent")
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        self.title = CTkLabel(self.frame, text="Connect to server", font=("Arial", 24))
        self.title.pack(pady=40)

        self.entry_name = CTkEntry(self.frame, placeholder_text="Введіть ім'я:", width=250, height=40)
        self.entry_name.pack(pady=10)

        self.entry_host = CTkEntry(self.frame, placeholder_text="Введіть хост:", width=250, height=40)
        self.entry_host.pack(pady=10)

        self.entry_port = CTkEntry(self.frame, placeholder_text="Введіть порт сервера:", width=250, height=40)
        self.entry_port.pack(pady=10)

        button = CTkButton(self.frame, text="Приєднатися", width=250, height=50, command=self.open_game)
        button.pack(pady=40)

    def open_game(self):
        self.name = self.entry_name.get()
        self.host = self.entry_host.get()
        self.port = int(self.entry_port.get())
        self.destroy()