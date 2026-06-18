# Quantum_Project4
My fourth quantum code
# Vertebrate Network Hub Grid

A NetworkX and Matplotlib script that models a custom topological grid containing specialized master hubs and localized fallback nodes.

## Project Overview
This project maps out a distinct topological network consisting of four core "Vertebrate" hub nodes and a single specialized "Cellular" node. The nodes are structurally interconnected with predefined paths representing distances, and the complete data grid is rendered as an interactive layout graph.

The grid explicitly initializes the following structure:
* **Vertebrate Hubs**: `K_Hub`, `L_Hub`, `H_Hub`, and `O_Hub` initialized with varying structural load metrics.
* **Cellular Node**: `Local_Cell` initialized with a distinct capacity value.
* **Network Links**: Inter-hub routes connecting `K_Hub` out to the other three master locations, plus a specific localized fallback link tying `L_Hub` straight to the `Local_Cell`.

---

## How It Works

### 1. Data Model Attributes
Every node in the network structure is injected with custom properties directly into the data frame:
* `type`: Categorizes the node function (`vertebrate` vs `cellular`).
* `load` / `capacity`: Defines operational telemetry for each node point.
* `distance`: Embedded weight attribute inside the edges defining physical routing costs between paths.

### 2. Layout Optimization & Rendering
1. **Force-Directed Mapping**: Positions the node layout dynamically across 2D space using a spring-layout calculation framework.
2. **Conditional Color Selection**: Evaluates the network properties to apply distinctive node shading logic.
3. **Typography Scaling**: Sets explicit node boundaries and label sizes to keep the topological text fully legible.

---

## Prerequisites & Installation

To run this visualization model, you must have Python along with the NetworkX and Matplotlib packages installed.

Install the required dependencies via pip:
```bash
pip install networkx matplotlib
```

---

## How to Run

1. Save the source code to a local script named `hub_grid.py`.
2. Launch the script directly from your command line:
```bash
python hub_grid.py
```

---

## Expected Output

Your execution environment will print the following terminal verification confirmation:
```text
Grid Model Online. Nodes mapped successfully.
```
Simultaneously, an interactive layout window will launch onto your screen, illustrating the centralized connection layout branching out from `K_Hub` alongside the direct local pairing between `L_Hub` and `Local_Cell`.
