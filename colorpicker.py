import tkinter as tk
import random
import time

class RandomColorDisplay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Rastgele Renk Gösterici")
        
        # Tam ekran yap
        self.root.attributes('-fullscreen', True)
        
        # ESC tuşu ile çıkış
        self.root.bind('<Escape>', lambda e: self.root.quit())
        
        # Ana canvas oluştur
        self.canvas = tk.Canvas(self.root, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # İlk rengi göster
        self.show_random_color()
        
        # Her 2 saniyede bir yeni renk göster
        self.auto_change_color()
    
    def generate_random_color(self):
        """Rastgele RGB renk üret ve hex kodunu döndür"""
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        return hex_color, f"RGB({r}, {g}, {b})"
    
    def show_random_color(self):
        """Rastgele rengi ekranda göster"""
        hex_color, rgb_text = self.generate_random_color()
        
        # Canvas'ı temizle
        self.canvas.delete("all")
        
        # Canvas'ı yeni renk ile doldur
        self.canvas.configure(bg=hex_color)
        
        # Ekran boyutlarını al
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        if width > 1 and height > 1:  # Canvas boyutları hazır olduğunda
            # Sağ alt köşeye renk kodunu yaz
            color_text = f"{hex_color.upper()}\n{rgb_text}"
            
            self.canvas.create_text(
                width - 20,  # Sağdan 20 piksel
                height - 20,  # Alttan 20 piksel
                text=color_text,
                fill="black",
                font=("Arial", 16, "bold"),
                anchor="se",  # Güneydoğu köşesi
                justify="right"
            )
    
    def auto_change_color(self):
        """Otomatik renk değiştirme"""
        self.show_random_color()
        self.root.after(2000, self.auto_change_color)  # 2000ms = 2 saniye
    
    def run(self):
        """Uygulamayı başlat"""
        # İlk gösterim için biraz bekle (canvas boyutları için)
        self.root.after(100, self.show_random_color)
        self.root.mainloop()

# Uygulamayı çalıştır
if __name__ == "__main__":
    app = RandomColorDisplay()
    print("Rastgele Renk Gösterici başlatıldı!")
    print("ESC tuşuna basarak çıkabilirsiniz.")
    print("Her 2 saniyede bir yeni renk gösterilecek.")
    app.run()
