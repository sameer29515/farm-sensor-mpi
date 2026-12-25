"""Reduce: combine water usage of all fields into total and maximum."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

water_litres = 100 + rank * 50
total = comm.reduce(water_litres, op=MPI.SUM, root=0)
highest = comm.reduce(water_litres, op=MPI.MAX, root=0)

if rank == 0:
    print(f"Total water used: {total} L")
    print(f"Highest usage by one field: {highest} L")
