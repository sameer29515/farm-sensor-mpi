"""Deadlock avoidance: two nodes exchange readings safely with sendrecv.

If both nodes call recv() first, each waits for the other forever (deadlock).
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if comm.Get_size() < 2:
    raise SystemExit("Run with at least 2 processes.")

if rank in (0, 1):
    other = 1 - rank
    mine = 25 + rank * 4  # temperature
    theirs = comm.sendrecv(mine, dest=other, source=other)
    print(f"Node {rank}: my temp {mine} C, neighbour temp {theirs} C", flush=True)
