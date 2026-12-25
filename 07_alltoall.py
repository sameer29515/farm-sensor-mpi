"""Alltoall: every node sends a separate message to every node."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

outgoing = [f"water from {rank} to {dest}" for dest in range(size)]
incoming = comm.alltoall(outgoing)
print(f"Node {rank} received: {incoming}", flush=True)
