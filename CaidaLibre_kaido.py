import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.image as mpimg
from mpl_toolkits.mplot3d import proj3d

print("---------- Este es el cálculo de caída libre ----------")
print("---------- La fórmula utilizada es h = ((vi + vf)/2)*t ----------")

opcion = int(input(
"¿Qué variable desea calcular?\n"
"1) Altura\n"
"2) Velocidad inicial\n"
"3) Tiempo\n"
"4) Velocidad final\n"
))

# ---------------- CALCULOS ----------------

if opcion == 1:
    vinicial = float(input("Ingrese la velocidad inicial: "))
    vfinal = float(input("Ingrese la velocidad final: "))
    tiempo = float(input("Ingrese el tiempo: "))

    altura = (((vinicial+vfinal)/2)*tiempo)

    print(f"La altura es de : {altura} m")


elif opcion == 2:
    altura = float(input("Ingrese la altura: "))
    vfinal = float(input("Ingrese la velocidad final: "))
    tiempo = float(input("Ingrese el tiempo: "))

    vinicial = (((2*altura)/tiempo)-vfinal)

    print(f"La velocidad inicial es de : {vinicial} m/s")


elif opcion == 3:
    altura = float(input("Ingrese la altura: "))
    vfinal = float(input("Ingrese la velocidad final: "))
    vinicial = float(input("Ingrese la velocidad inicial: "))

    tiempo = ((altura)/((vinicial+vfinal)/2))

    print(f"El tiempo es de : {tiempo} s")


elif opcion == 4:
    altura = float(input("Ingrese la altura: "))
    vinicial = float(input("Ingrese la velocidad inicial: "))
    tiempo = float(input("Ingrese el tiempo: "))

    vfinal = (((2*altura)/tiempo)-vinicial)

    print(f"La velocidad final es de : {vfinal} m/s")

else:
    print("No está ingresando una opción del 1 al 4")
    exit()


# ----------- SIMULACION ------------

frames = 40
tiempos = np.linspace(0, tiempo, frames)

z = altura - (altura*(tiempos/tiempo))

x = np.zeros_like(z)
y = np.zeros_like(z)


fig = plt.figure(figsize=(12,7))
fig.patch.set_facecolor("black")

ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("black")

ax.set_xlim(-5,5)
ax.set_ylim(-5,5)
ax.set_zlim(0,altura+10)

ax.set_xlabel("X",color="white")
ax.set_ylabel("Y",color="white")
ax.set_zlabel("Altura",color="white")

fig.text(
0.05,0.92,
"Simulación de Caída Libre",
color="white",
fontsize=18
)

fig.text(
0.05,0.83,
f"Altura = {altura:.2f} m\n\nTiempo = {tiempo:.2f} s",
color="cyan",
fontsize=12
)


BASE_DIR = os.path.dirname(__file__)

ruta_monkey = os.path.join(BASE_DIR,"monkey.png")
ruta_dragon = os.path.join(BASE_DIR,"kaido.png")

monkey = mpimg.imread(ruta_monkey)
dragon = mpimg.imread(ruta_dragon)

monkey_ax = fig.add_axes([0.45,0.8,0.18,0.18])
monkey_ax.imshow(monkey)
monkey_ax.axis("off")

dragon_ax = fig.add_axes([0.3,0.75,0.45,0.45])
dragon_ax.imshow(dragon)
dragon_ax.axis("off")

trayectoria, = ax.plot([],[],[],color="white",lw=3)


def actualizar(i):

    px = x[i]
    py = y[i]
    pz = z[i]

    trayectoria.set_data(x[:i+1],y[:i+1])
    trayectoria.set_3d_properties(z[:i+1])

    x2,y2,_ = proj3d.proj_transform(px,py,pz,ax.get_proj())
    display = ax.transData.transform((x2,y2))
    fig_coords = fig.transFigure.inverted().transform(display)

    monkey_ax.set_position([
        fig_coords[0]-0.08,
        fig_coords[1]-0.08,
        0.18,
        0.18
    ])

    return trayectoria,


ani = FuncAnimation(
fig,
actualizar,
frames=frames,
interval=40
)

plt.show()