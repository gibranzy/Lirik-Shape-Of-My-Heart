import time
import sys

# Format: (Teks, Kecepatan mengetik per huruf, Jeda setelah baris selesai)
lyrics_sequence = [
    ("I'm lookin' back on things I've done", 0.14, 0.0),
    ("I never wanna play the same old part", 0.14, 0.0),
    ("I'll keep you in the dark", 0.15, 0.0),
    ("Now let me show you the shape of my heart", 0.16, 0.3), 
    
    # JEDA/SPASI setelah 4 baris
    ("", 0, 0.0),  # Baris kosong dengan jeda 0.5 detik
    
    ("Looking back on the things I've done", 0.10, 0.0),
    ("I was trying to be someone", 0.14, 0.0),
    ("I played my part, kept you in the dark", 0.10, 0.0),
    ("Now let me show you the shape of my heart", 0.09, 0.0),
    ("(Now let me show you the true shape of my heart!)", 0.11, 0.3),
    
    # JEDA/SPASI setelah chorus
    ("", 0, 0.0),  # Baris kosong dengan jeda 0.5 detik
    
    ("Looking back on the things I've done", 0.14, 0.0),
    ("I was trying to be someone", 0.14, 0.0),
    ("I played my part, kept you in the dark", 0.04, 0.0),
    ("Now let me show you the shape of my heart", 0.14, 0.3),
    
    # JEDA/SPASI sebelum outro
    ("", 0, 0.0),  # Baris kosong dengan jeda lebih panjang
    
    ("Show you the shape of my heart...", 0.05, 2.5)
]

def print_with_rhythm(text, type_speed, pause_after):
    """Mencetak teks per huruf, lalu jeda"""
    if text == "":
        # Jika teks kosong, langsung print baris baru
        print()
        time.sleep(pause_after)
    else:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(type_speed)
        print()
        time.sleep(pause_after)

print("🎵 Shape of My Heart - Backstreet Boys 🎵\n")
time.sleep(1)

for line, speed, pause in lyrics_sequence:
    print_with_rhythm(line, speed, pause)

print("\n🎵 Lagu selesai 🎵")