import numpy as np
import sounddevice as sd
import tkinter as tk
import matplotlib.pyplot as plt

# PARAMETRELER

fs = 8000          # Örnekleme frekansı (Nyquist'e uygun)
duration = 0.4     # Tuş süresi (saniye)

# DTMF FREKANS TABLOSU

dtmf = {
    "1": (697,1209), "2": (697,1336), "3": (697,1477), "A": (697,1633),
    "4": (770,1209), "5": (770,1336), "6": (770,1477), "B": (770,1633),
    "7": (852,1209), "8": (852,1336), "9": (852,1477), "C": (852,1633),
    "*": (941,1209), "0": (941,1336), "#": (941,1477), "D": (941,1633)
}

# DTMF SİNYAL ÜRETİMİ

def generate_tone(f_low, f_high):
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    
    signal = np.sin(2*np.pi*f_low*t) + np.sin(2*np.pi*f_high*t)
    
    # Normalizasyon (clipping önleme)
    signal = signal / np.max(np.abs(signal))
    
    return t, signal


# TUŞ BASILDIĞINDA ÇALIŞACAK FONKSİYON

def play_tone(key):
    f_low, f_high = dtmf[key]
    
    t, signal = generate_tone(f_low, f_high)
    
    # SES ÇALMA
    sd.play(signal, fs)
    
    # ZAMAN DOMAIN GRAFİĞİ
   
    plt.figure()
    plt.plot(t, signal)
    plt.title(f"{key} Tuşu - Zaman Domeni\n{f_low} Hz + {f_high} Hz")
    plt.xlabel("Zaman (s)")
    plt.ylabel("Genlik")
    plt.grid()
    plt.show()

    # FREKANS DOMAIN (FFT)
    
    fft_signal = np.fft.fft(signal)
    freqs = np.fft.fftfreq(len(signal), 1/fs)

    plt.figure()
    plt.plot(freqs[:len(freqs)//2],
             np.abs(fft_signal)[:len(freqs)//2])
    plt.title(f"{key} Tuşu - Frekans Domeni (FFT)")
    plt.xlabel("Frekans (Hz)")
    plt.ylabel("Genlik")
    plt.grid()
    plt.show()


# GUI OLUŞTURMA

root = tk.Tk()
root.title("DTMF Keypad")
root.geometry("400x400")

keys = [
    ['1','2','3','A'],
    ['4','5','6','B'],
    ['7','8','9','C'],
    ['*','0','#','D']
]

for r, row in enumerate(keys):
    for c, key in enumerate(row):
        button = tk.Button(root,
                           text=key,
                           width=6,
                           height=3,
                           font=("Arial", 16),
                           command=lambda k=key: play_tone(k))
        button.grid(row=r, column=c, padx=5, pady=5)

root.mainloop()