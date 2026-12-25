"""Broadcast: control room sends the same settings to all nodes."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

settings = {"min_moisture": 40, "interval_min": 10} if rank == 0 else None
settings = comm.bcast(settings, root=0)
print(f"Node {rank} received settings: {settings}", flush=True)
