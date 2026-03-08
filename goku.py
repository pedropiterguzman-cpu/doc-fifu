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
print("Movimiento rectilíneo uniformemente acelerado (MRUA)")
print("Cálculo de DISTANCIA\n")

v0 = float(input("Ingrese la velocidad inicial (m/s): "))
a  = float(input("Ingrese la aceleración (m/s²): "))
t  = float(input("Ingrese el tiempo (s): "))

# ─────────────────────────────────
# CÁLCULO DE DISTANCIA
# ─────────────────────────────────
x0 = 0
distancia = x0 + v0*t + 0.5*a*t**2

print(f"\nDistancia recorrida: {distancia:.2f} m")

# ─────────────────────────────────
# DATOS PARA ANIMACIÓN
# ─────────────────────────────────
frames = 240
tiempos = np.linspace(0, t, frames)

x = x0 + v0*tiempos + 0.5*a*tiempos**2

# ─────────────────────────────────
# FIGURA
# ─────────────────────────────────
fig = plt.figure(figsize=(11,6.2))
fig.patch.set_facecolor("black")

ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("black")

ax.set_xlim(-1, distancia*1.9)
ax.set_ylim(-2.8,2.8)
ax.set_zlim(-2.8,2.8)

# suelo
X,Y = np.meshgrid(
np.linspace(0,distancia*1.9,15),
np.linspace(-2.8,2.8,15)
)

Z = np.zeros_like(X)

ax.plot_surface(X,Y,Z,color="#111111",alpha=0.12)

# ejes
ax.plot([0,distancia*1.9],[0,0],[0,0],color="white",lw=1.2,alpha=0.6)
ax.plot([0,0],[-2.8,2.8],[0,0],color="white",lw=1.2,alpha=0.6)
ax.plot([0,0],[0,0],[-2.8,2.8],color="white",lw=1.2,alpha=0.6)

ax.set_xlabel("X (m)",color="white")
ax.set_ylabel("Y",color="white")
ax.set_zlabel("Z",color="white")

ax.set_title("MRUA - TOJI",color="white")

# texto fijo
ax.text2D(
0.62,0.88,
f"Distancia total = {distancia:.2f} m\n"
f"Tiempo = {t:.2f} s\n"
f"Aceleración = {a:.2f} m/s²",
transform=ax.transAxes,
color="#cccccc",
bbox=dict(boxstyle="round",facecolor="black",alpha=0.6)
)

texto = ax.text2D(0.02,0.88,"",transform=ax.transAxes,color="#00ffcc")

# ─────────────────────────────────
# IMAGEN
# ─────────────────────────────────
BASE_DIR = os.path.dirname(__file__)
img = mpimg.imread(os.path.join(BASE_DIR,"toji.png"))

toji_ax = fig.add_axes([0,0,0.13,0.26])
toji_ax.imshow(img)
toji_ax.axis("off")

# trayectoria
trayectoria, = ax.plot([],[],[],color="white",alpha=0.25,lw=2.5)

# aura
aura, = ax.plot([],[],[],color="#a020f0",linewidth=7.5,alpha=0.28)

# partículas
num_particulas = 95
particulas = ax.scatter(
np.zeros(num_particulas),
np.zeros(num_particulas),
np.zeros(num_particulas),
color="#bb33ff",
s=18,
alpha=0.75
)

# ─────────────────────────────────
# FUNCIÓN ANIMACIÓN
# ─────────────────────────────────
def actualizar(i):

    trayectoria.set_data(x[:i+1],np.zeros(i+1))
    trayectoria.set_3d_properties(np.zeros(i+1))

    aura.set_data(x[:i+1],np.zeros(i+1))
    aura.set_3d_properties(np.zeros(i+1))

    aura.set_linewidth(6.5 + 2.8*np.sin(i*0.22))

    px = x[i]
    py = 0
    pz = 0

    px_part = px + np.random.normal(-0.65,0.48,num_particulas)
    py_part = py + np.random.normal(0,0.52,num_particulas)
    pz_part = pz + np.random.normal(0,0.48,num_particulas)

    particulas._offsets3d = (px_part,py_part,pz_part)

    particulas.set_sizes(np.random.uniform(9,28,num_particulas))

    x2,y2,_ = proj3d.proj_transform(px,py,pz,ax.get_proj())

    display = ax.transData.transform((x2,y2))
    fig_coords = fig.transFigure.inverted().transform(display)

    toji_ax.set_position([
    fig_coords[0]-0.068,
    fig_coords[1]-0.135,
    0.13,
    0.26
    ])

    v_actual = v0 + a*tiempos[i]

    texto.set_text(
    f"t = {tiempos[i]:.2f} s\n"
    f"x = {x[i]:.2f} m\n"
    f"v = {v_actual:.2f} m/s"
    )

    progreso = i/(frames-1)

    zoom_factor = 0.145 + (progreso**1.42)*1.05

    x_window = distancia*zoom_factor*1.72
    y_window = 4.8*zoom_factor
    z_window = 4.4*zoom_factor

    lead = x_window*0.245

    ax.set_xlim(px - lead*0.65 , px + x_window - lead*0.35)
    ax.set_ylim(-y_window/2,y_window/2)
    ax.set_zlim(-z_window/2,z_window/2)

    azim = 29 + progreso*26 + np.sin(progreso*9.5)*5.5
    elev = 20.5 + np.sin(progreso*7)*6.5

    ax.view_init(elev=elev,azim=azim)

    return trayectoria,aura,particulas,texto

# animación
ani = FuncAnimation(
fig,
actualizar,
frames=frames,
interval=32,
blit=False,
repeat=True
)

plt.tight_layout()
plt.show()