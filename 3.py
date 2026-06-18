import networkx as nx
import matplotlib.pyplot as plt

#graph
grid = nx.Graph()

#add Nodes
grid.add_node("K_Hub", type="vertebrate", load=500)
grid.add_node("L_Hub", type="vertebrate", load=300)
grid.add_node("H_Hub", type="vertebrate", load=400)
grid.add_node("O_Hub", type="vertebrate", load=350)

#add a 'Cellular' Node
grid.add_node("Local_Cell", type="cellular", capacity=100)

#connect the nodes with edges
grid.add_edge("K_Hub", "L_Hub", distance=540)
grid.add_edge("K_Hub", "H_Hub", distance=480)
grid.add_edge("K_Hub", "O_Hub", distance=440)
grid.add_edge("L_Hub", "Local_Cell", distance=30) # Local fallback connection

#map
pos = nx.spring_layout(grid)
nx.draw(grid, pos, with_labels=True, node_color='amber' if 'cellular' in grid else 'lightgreen', node_size=2500, font_size=10)

print("Grid Model Online. Nodes mapped successfully.")
plt.show()