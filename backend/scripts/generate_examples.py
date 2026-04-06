import os
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

# Simple compact shape (Circle-like square)
def generate_compact():
    t = np.linspace(0, 2*np.pi, 50)
    x = 0.5 + 0.4 * np.cos(t)
    y = 0.5 + 0.4 * np.sin(t)
    return np.column_stack((x, y)).tolist()

# Gerrymandered shape (U-shaped with tentacles)
def generate_gerrymandered():
    # Outer U shape
    t = np.linspace(0, np.pi, 25)
    x_outer = 0.5 + 0.4 * np.cos(t)
    y_outer = 0.2 + 0.6 * np.sin(t)
    
    # Inner U shape
    t_inner = np.linspace(np.pi, 0, 25)
    x_inner = 0.5 + 0.2 * np.cos(t_inner)
    y_inner = 0.2 + 0.4 * np.sin(t_inner)
    
    coords = np.vstack((np.column_stack((x_outer, y_outer)), np.column_stack((x_inner, y_inner))))
    
    # Add a jagged 'tentacle'
    tentacle_x = np.array([0.7, 0.8, 0.9, 0.8, 0.7])
    tentacle_y = np.array([0.2, 0.3, 0.1, -0.1, 0.0])
    coords = np.vstack((coords, np.column_stack((tentacle_x, tentacle_y))))
    return coords.tolist()

def save_shape(name, points, out_dir):
    # Save GeoJSON struct
    with open(os.path.join(out_dir, f'{name}.json'), 'w') as f:
        json.dump(points, f)
        
    # Save Image
    plt.figure(figsize=(4, 4))
    poly = plt.Polygon(points, color='#3b82f6', alpha=0.8)
    plt.gca().add_patch(poly)
    plt.xlim(0, 1)  # Scale might go slightly out of bounds but it's fine for examples
    plt.ylim(-0.2, 1)
    plt.axis('off')
    plt.savefig(os.path.join(out_dir, f'{name}.png'), bbox_inches='tight', pad_inches=0, transparent=True)
    plt.close()

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(base_dir, 'static', 'examples')
    ensure_dir(out_dir)
    
    print("Generating examples to", out_dir)
    save_shape('CA-13', generate_compact(), out_dir) # Make CA-13 compact (Fair)
    save_shape('TX-03', generate_gerrymandered(), out_dir) # Make TX-03 gerrymandered
    save_shape('NC-01', generate_compact(), out_dir) # Compact but smaller
    
    # Adjusting arrays for others
    t = np.linspace(0, 2*np.pi, 5)
    x_sq = 0.5 + 0.3 * np.cos(t)
    y_sq = 0.5 + 0.3 * np.sin(t)
    save_shape('FL-05', np.column_stack((x_sq, y_sq)).tolist(), out_dir)
    
    print("Done.")
