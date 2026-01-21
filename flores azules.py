from PIL import Image, ImageDraw

# Crear imagen transparente
size = 512
img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
draw = ImageDraw.Draw(img)

# Dibujar un corazón con coordenadas
w, h = size, size
heart = [
    (w*0.5, h*0.75),
    (w*0.9, h*0.35),
    (w*0.75, h*0.1),
    (w*0.5, h*0.25),
    (w*0.25, h*0.1),
    (w*0.1, h*0.35)
]

draw.polygon(heart, fill=(255, 0, 0, 255))

# Suavizar esquinas redibujando círculos en cada vértice
r = int(size*0.12)
for x, y in [(w*0.25, h*0.1), (w*0.5, h*0.25), (w*0.75, h*0.1)]:
    draw.ellipse((x-r, y-r, x+r, y+r), fill=(255,0,0,255))

# Guardar archivo
path = "/mnt/data/corazon.png"
img.save(path, "PNG")
path

