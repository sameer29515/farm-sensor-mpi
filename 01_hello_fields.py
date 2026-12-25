"""Hello World: every process is one field sensor node."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

print(f"Sensor node {rank} of {size} is online", flush=True)
