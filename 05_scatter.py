"""Scatter: control room gives each node a different crop."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

CROPS = ["Wheat", "Rice", "Cotton", "Sugarcane", "Maize"]
tasks = [CROPS[i % len(CROPS)] for i in range(size)] if rank == 0 else None

crop = comm.scatter(tasks, root=0)
print(f"Node {rank} is monitoring {crop}", flush=True)
