# ─────────────────────────────────
# IMPORTACIÓN DE LIBRERÍAS
# ─────────────────────────────────
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.image as mpimg
from mpl_toolkits.mplot3d import proj3d

# ─────────────────────────────────
# ENTRADA DE DATOS
# ─────────────────────────────────
print("----- SIMULADOR TIRO PARABÓLICO 3D: RAYO ENERGÉTICO -----\n")

v0 = float(input("Velocidad inicial (m/s): "))

print()

angulo = float(input("Ángulo de lanzamiento (grados): "))

print()

# MOSTRAR LOS DATOS INGRESADOS
print("----- DATOS INGRESADOS -----\n")
print("Velocidad inicial (m/s):", v0)
print()
print("Ángulo de lanzamiento (grados):", angulo)
print()

g = 9.8

angulo_rad = np.radians(angulo)

# ─────────────────────────────────
# TIEMPO TOTAL
# ─────────────────────────────────
t_total = (2 * v0 * np.sin(angulo_rad)) / g

frames = 120
tiempos = np.linspace(0, t_total, frames)

# ─────────────────────────────────
# ECUACIONES DEL MOVIMIENTO
# ─────────────────────────────────
x = v0 * np.cos(angulo_rad) * tiempos
z = v0 * np.sin(angulo_rad) * tiempos - 0.5 * g * tiempos**2
y = np.zeros_like(x)

distancia = x.max()

# ─────────────────────────────────
# FIGURA
# ─────────────────────────────────
fig = plt.figure(figsize=(11,6))
fig.patch.set_facecolor("black")

ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("black")

ax.set_xlim(-1, distancia*1.6)
ax.set_ylim(-3,3)
ax.set_zlim(0, max(z)*1.4)

# suelo
X,Y = np.meshgrid(
np.linspace(0,distancia*1.6,15),
np.linspace(-3,3,15)
)

Z = np.zeros_like(X)

ax.plot_surface(X,Y,Z,color="#111111",alpha=0.2)

ax.set_title("SIMULADOR DE TIRO PARABÓLICO",color="white")

# ─────────────────────────────────
# HUD DE INFORMACIÓN
# ─────────────────────────────────
texto = ax.text2D(
0.02,
0.80,
"",
transform=ax.transAxes,
color="#00ffff",
fontsize=11
)

# ─────────────────────────────────
# CARGAR IMAGEN
# ─────────────────────────────────
BASE_DIR = os.path.dirname(__file__)
ruta_img = os.path.join(BASE_DIR,"rayo.png")

if os.path.exists(ruta_img):
    img = mpimg.imread(ruta_img)
else:
    img = np.ones((10,10,3))

sprite_ax = fig.add_axes([0,0,0.13,0.26],anchor="C")
sprite_ax.imshow(img)
sprite_ax.axis("off")

# ─────────────────────────────────
# OBJETOS DE ANIMACIÓN
# ─────────────────────────────────
trayectoria, = ax.plot([],[],[],color="white",alpha=0.4,lw=2)

aura, = ax.plot([],[],[],color="#00ffff",linewidth=7,alpha=0.3)

num_particulas = 90

particulas = ax.scatter(
np.zeros(num_particulas),
np.zeros(num_particulas),
np.zeros(num_particulas),
color="#00ffff",
s=20,
alpha=0.7
)

# ─────────────────────────────────
# FUNCIÓN DE ANIMACIÓN
# ─────────────────────────────────
def actualizar(i):

    trayectoria.set_data(x[:i+1],y[:i+1])
    trayectoria.set_3d_properties(z[:i+1])

    aura.set_data(x[:i+1],y[:i+1])
    aura.set_3d_properties(z[:i+1])

    aura.set_linewidth(6 + 2*np.sin(i*0.2))

    px = x[i]
    py = y[i]

    pz = max(0, z[i])

    px_p = px + np.random.normal(0,0.4,num_particulas)
    py_p = py + np.random.normal(0,0.4,num_particulas)
    pz_p = pz + np.random.normal(0,0.4,num_particulas)

    particulas._offsets3d = (px_p,py_p,pz_p)

    x2,y2,_ = proj3d.proj_transform(px,py,pz,ax.get_proj())

    display = ax.transData.transform((x2,y2))
    fig_coords = fig.transFigure.inverted().transform(display)

    sprite_ax.set_position([
        fig_coords[0]-0.065,
        fig_coords[1]-0.13,
        0.13,
        0.26
    ])

    vx = v0*np.cos(angulo_rad)
    vz = v0*np.sin(angulo_rad) - g*tiempos[i]

    v_actual = np.sqrt(vx**2 + vz**2)

    texto.set_text(

"----- DATOS INICIALES -----\n\n"

f"Velocidad inicial: {v0} m/s\n"
f"Ángulo de lanzamiento: {angulo}°\n"
f"Gravedad: {g} m/s²\n"

"\n"

"----- TIEMPO -----\n\n"

f"Tiempo actual: {tiempos[i]:.2f} s\n"

"\n"

"----- POSICIÓN -----\n\n"

f"Posición X: {px:.2f} m\n"
f"Altura Z: {pz:.2f} m\n"

"\n"

"----- VELOCIDAD -----\n\n"

f"Velocidad actual: {v_actual:.2f} m/s"

    )

    ax.view_init(elev=25,azim=40+i*0.1)

    return trayectoria,aura,particulas,texto

# ─────────────────────────────────
# ANIMACIÓN
# ─────────────────────────────────
ani = FuncAnimation(
fig,
actualizar,
frames=frames,
interval=32,
blit=False,
repeat=True
)

plt.show()