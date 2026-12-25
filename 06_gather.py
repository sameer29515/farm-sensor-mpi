"""Gather: control room collects one reading from every node."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

temperature = 28 + rank * 2
readings = comm.gather(temperature, root=0)

if rank == 0:
    print(f"All temperatures: {readings}")
    print(f"Hottest field: {readings.index(max(readings))}")
