import numpy as np
from scipy.spatial.distance import euclidean
import plotly.graph_objects as go

# Generate 5 vectors in 3D space and matching classes
vectors = np.random.rand(5, 3)
classes = np.array([1, 0, 1, 0, 1])

# Read the query vector
query_text = input("Enter the query point (3D vector) separated by spaces: ").split()
if len(query_text) != 3:
    raise ValueError("Please enter exactly three coordinates.")
query_vector = np.array(list(map(float, query_text)))

# Calculate Euclidean distances and find the nearest neighbour
distance = [euclidean(query_vector, vec) for vec in vectors]
nearest_neighbour_index = int(np.argmin(distance))
nearest_vec = vectors[nearest_neighbour_index]
min_dist = distance[nearest_neighbour_index]
print("The class of the nearest neighbour is:", classes[nearest_neighbour_index])

all_vectors = np.vstack([vectors, query_vector])
colors = ["red" if cls == 1 else "blue" for cls in classes] + ["green"]
labels = [f"Vec {i} (Class {cls})" for i, cls in enumerate(classes)] + ["Query Vector"]


def make_arrow_traces(t):
    traces = []
    for vec, color, name in zip(all_vectors, colors, labels):
        scaled = vec * t
        traces.append(go.Scatter3d(
            x=[0, scaled[0]], y=[0, scaled[1]], z=[0, scaled[2]],
            mode="lines", line=dict(color=color, width=5), name=name,
            showlegend=bool(t == 1.0),
        ))
        traces.append(go.Cone(
            x=[scaled[0]], y=[scaled[1]], z=[scaled[2]],
            u=[vec[0]], v=[vec[1]], w=[vec[2]],
            sizemode="absolute", sizeref=0.08, anchor="tip",
            colorscale=[[0, color], [1, color]], showscale=False,
        ))

    q_scaled = query_vector * t
    nn_scaled = nearest_vec * t
    traces.append(go.Scatter3d(
        x=[q_scaled[0], nn_scaled[0]],
        y=[q_scaled[1], nn_scaled[1]],
        z=[q_scaled[2], nn_scaled[2]],
        mode="lines", line=dict(color="black", width=4, dash="dot"),
        name=f"Nearest Distance ({min_dist:.2f})",
        showlegend=bool(t == 1.0),
    ))
    return traces


steps = np.linspace(0.05, 1.0, 20)
frames = [go.Frame(data=make_arrow_traces(t), name=f"{t:.2f}") for t in steps]
max_val = float(np.max(np.abs(all_vectors)) * 1.1)

fig = go.Figure(
    data=make_arrow_traces(steps[0]),
    layout=go.Layout(
        title="3D Nearest Neighbor Vector Animation",
        scene=dict(
            xaxis=dict(range=[0, max_val], title="X-axis"),
            yaxis=dict(range=[0, max_val], title="Y-axis"),
            zaxis=dict(range=[0, max_val], title="Z-axis"),
            aspectmode="cube",
        ),
        updatemenus=[dict(
            type="buttons", showactive=False,
            buttons=[
                dict(label="Play", method="animate", args=[None, {
                    "frame": {"duration": 50, "redraw": True},
                    "fromcurrent": True,
                }]),
                dict(label="Pause", method="animate", args=[ [None], {
                    "frame": {"duration": 0}, "mode": "immediate",
                }]),
            ],
        )],
    ),
    frames=frames,
)
fig.show()
fig.write_html("animation.html")
