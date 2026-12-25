# Smart Farm Sensor Network (MPI with mpi4py)

Chapter 4 (message passing) concepts of *Python Parallel Programming Cookbook, 2nd Edition* (Packt), applied to a smart farm.

## Theory
**MPI** (Message Passing Interface) lets separate processes work together by sending messages. Each process has its own memory and a number called its **rank**. A group of processes that can talk to each other is a **communicator** (`COMM_WORLD` contains all of them).

## Use case
Each process is a sensor node in a field; rank 0 is also the control room. Readings are sample values.

## Files

| File | Concept | Scenario |
|---|---|---|
| `01_hello_fields.py` | Rank and size | Nodes come online |
| `02_point_to_point.py` | `send`, `recv` | Moisture reports |
| `03_deadlock_problem.py` | `sendrecv` | Safe exchange of readings |
| `04_broadcast.py` | `bcast` | Same settings for all |
| `05_scatter.py` | `scatter` | Assign crops |
| `06_gather.py` | `gather` | Collect temperatures |
| `07_alltoall.py` | `alltoall` | Messages between all nodes |
| `08_reduce.py` | `reduce` | Total and maximum water use |
| `09_virtual_topology.py` | Cartesian topology | Field grid neighbours |

## How to run
Install an MPI library (Windows: Microsoft MPI; Ubuntu: `sudo apt install openmpi-bin libopenmpi-dev`), then:

```bash
pip install mpi4py
mpiexec -n 4 python 01_hello_fields.py
```

Run the other files the same way. The order of output lines can change between runs.
