import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
x=np.linspace(-2,2,100)
y=np.linspace(-2,2,100)
X,Y=np.meshgrid(x,y)
def Z_func(X,Y,t=0):
    return np.sin(X+0.1*t)*np.cos(Y-0.1*t)
Z= Z_func (X,Y,t=0)
fig=plt.figure(figsize=(8,6))
ax= fig.add_subplot(111, projection='3d')
def update(frames):
    ax.clear()
    Z=Z_func(X,Y, frames)
    ax.plot_surface(X,Y,Z, cmap='viridis')
    ax.set_title('3D visualization of a traveling wave')
    ax.set_xlabel('spatial position in X.')
    ax.set_ylabel('spatial position in Y')
    ax.set_zlabel('amplitude of the wave')
    ax.set_zlim(-1,1)
    return[]
anim= FuncAnimation(fig, update, frames=np.arange(0,360,2),interval=15)
anim.save(' Wave function travelling 2.mp4', writer='ffmpeg', fps=15)
plt.show()